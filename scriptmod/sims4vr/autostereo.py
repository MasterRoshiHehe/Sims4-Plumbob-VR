"""Stereo while playing on a lot; the virtual screen in menus and loading screens.

Wraps Zone.on_loading_screen_animation_finished (the loading screen is gone and
play starts) and Zone.on_teardown (leaving the lot: main menu, world map,
travel). The DLL ignores both when auto_stereo = 0 in sims4vr.ini, and with
play_mode = body play starts in first person.
"""
import zone

from sims4vr import hooks, native


def _log_sim_mods():
    """One log line: which simulation-timing mods are loaded (they share TimeService.update, the
    autonomy queue and InteractionQueue.append with this mod). Read-only."""
    import sys
    found = [label for key, label in (
        ('sim_overhaul', 'Lucien Simulation Overhaul'), ('SimulationFlowUnleashed', 'Simulation Flow Unleashed'),
        ('New_SLF_injector', 'SFU injector'), ('tyjokr_QueueGuard', 'QueueGuard')) if key in sys.modules]
    native._log('sim mods loaded: {}'.format(', '.join(found) if found else 'none'))


def _sim_present():
    """True when one of your Sims is on the lot (instanced); False for build-only or empty lots."""
    try:
        import services
        if services.get_active_sim() is not None:
            return True
        client = services.client_manager().get_first_client()
        if client is not None:
            return any(si.is_instanced() for si in client.selectable_sims)
        return False
    except Exception as e:
        native._log('autostereo: Sim check failed: {!r}'.format(e))
        return True  # unsure: keep the old behaviour


def _wrap(name, playing):
    def wrapper(original, self, *args, **kwargs):
        if playing:
            try:
                _log_sim_mods()
            except Exception:
                pass
        if not playing:
            steps = [('body', 'disable'), ('controls', 'stop')]
        else:
            steps = [('controls', 'start')]
            try:  # developer probe: absent from public builds
                import importlib.util
                if importlib.util.find_spec('sims4vr.probe') is not None:
                    steps.insert(0, ('probe', 'start'))
            except Exception:
                pass
        for module, call in steps:  # each on its own: one failing doesn't block the rest
            try:
                getattr(__import__('sims4vr.' + module, fromlist=[call]), call)()
            except Exception as e:
                native._log('autostereo {}: {}.{} failed: {!r}'.format(name, module, call, e))
        try:
            if native.on_gameplay(playing) == 2:
                from sims4vr import body
                if not _sim_present():  # empty lot / placing a lot (user 2026-11-30): third person, no Sim to follow
                    native._log('play_mode body: no Sim on this lot, staying in third person')
                    return original(self, *args, **kwargs)
                native._log('play_mode body: first person on {}'.format(body.enable()))
                from sims4vr import loadshut
                loadshut.begin()
        except Exception as e:
            native._log('autostereo {}: {!r}'.format(name, e))
        return original(self, *args, **kwargs)

    hooks.hook('autostereo', zone.Zone, name, wrapper)


_wrap('on_loading_screen_animation_finished', True)
_wrap('on_teardown', False)
