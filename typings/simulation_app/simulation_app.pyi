from __future__ import annotations
import argparse as argparse
import asyncio as asyncio
import builtins as builtins
import carb as carb
import faulthandler as faulthandler
import omni as omni
import os as os
import re as re
import signal as signal
import sys as sys
import time as time
import typing
from typing import Any
__all__: list[str] = ['Any', 'SimulationApp', 'argparse', 'asyncio', 'builtins', 'carb', 'faulthandler', 'omni', 'os', 're', 'signal', 'sys', 'time']
class SimulationApp:
    """
    Helper class to launch Omniverse Toolkit.
    
        Omniverse loads various plugins at runtime which cannot be imported unless
        the Toolkit is already running. Thus, it is necessary to launch the Toolkit first from
        your python application and then import everything else.
    
        Usage:
    
        .. code-block:: python
    
            # At top of your application
            from isaacsim.simulation_app import SimulationApp
            config = {
                 width: "1280",
                 height: "720",
                 headless: False,
            }
            simulation_app = SimulationApp(config)
    
            # Rest of the code follows
            ...
            simulation_app.close()
    
        Note:
                The settings in :obj:`DEFAULT_LAUNCHER_CONFIG` are overwritten by those in :obj:`config`.
    
        Arguments:
            config (dict): A dictionary containing the configuration for the app. (default: None)
            experience (str): Path to the application config loaded by the launcher.
                If not specified, the launcher will load one of the following experience files in order
                (where ``$EXP_PATH`` points to the ``apps`` folder in a default Isaac Sim setup):
    
                - ``$EXP_PATH/omni.isaac.sim.python.kit``
                - ``$EXP_PATH/isaacsim.exp.base.python.kit``
                - ``$EXP_PATH/isaacsim.exp.base.kit``
        
    """
    DEFAULT_LAUNCHER_CONFIG: typing.ClassVar[dict] = {'headless': True, 'hide_ui': None, 'active_gpu': None, 'physics_gpu': 0, 'multi_gpu': True, 'max_gpu_count': None, 'sync_loads': True, 'width': 1280, 'height': 720, 'window_width': 1440, 'window_height': 900, 'display_options': 3094, 'subdiv_refinement_level': 0, 'renderer': 'RaytracedLighting', 'anti_aliasing': 3, 'samples_per_pixel_per_frame': 64, 'denoiser': True, 'max_bounces': 4, 'max_specular_transmission_bounces': 6, 'max_volume_bounces': 4, 'open_usd': None, 'fast_shutdown': True, 'profiler_backend': list(), 'create_new_stage': True, 'extra_args': list(), 'enable_crashreporter': True, 'limit_cpu_threads': 32, 'disable_viewport_updates': False, 'experience': '/home/charles/isaacsim/apps/isaacsim.exp.base.python.kit'}
    def __del__(self):
        """
        Destructor for the SimulationApp class.
        
                Warns if the application is still running when Python exits,
                indicating that close() was not called properly.
                
        """
    def __init__(self, launch_config: dict = None, experience: str = '') -> None:
        """
        Initialize the SimulationApp with specified configuration.
        
                Launches the Omniverse Toolkit with the provided configuration settings.
                The settings in DEFAULT_LAUNCHER_CONFIG are overwritten by those in launch_config.
        
                Args:
                    launch_config: A dictionary containing the configuration for the app.
                        See DEFAULT_LAUNCHER_CONFIG for available options.
                    experience: Path to the application config loaded by the launcher.
                        If not specified, loads one of the default experience files in order.
        
                Example:
        
                .. code-block:: python
        
                    >>> from isaacsim.simulation_app import SimulationApp
                    >>> config = {
                    ...     "width": 1280,
                    ...     "height": 720,
                    ...     "headless": False,
                    ... }
                    >>> simulation_app = SimulationApp(config)
                    >>> # Rest of the code follows
                    >>> simulation_app.close()
                
        """
    def _prepare_ui(self) -> None:
        """
        Dock the windows in the UI if they exist.
        """
    def _set_render_settings(self, default: bool = False) -> None:
        """
        Set render settings to those in config.
        
                Note:
                    This should be used in case a new stage is opened and the desired config needs
                    to be re-applied.
        
                Args:
                    default (bool, optional): Whether to setup RTX default or non-default settings. Defaults to False.
                
        """
    def _start_app(self) -> None:
        """
        Launch the Omniverse application.
        """
    def _wait_for_viewport(self) -> None:
        ...
    def close(self, wait_for_replicator = True, skip_cleanup = False) -> None:
        """
        Close the running Omniverse Toolkit application.
        
                Performs cleanup and shuts down the application. Can either perform
                a graceful shutdown with full cleanup or an immediate exit.
        
                Args:
                    wait_for_replicator: Whether to wait for replicator workflows to complete
                        before shutdown.
                    skip_cleanup: If True, performs immediate exit without cleanup.
                        If False, performs graceful shutdown with full cleanup.
        
                Example:
        
                .. code-block:: python
        
                    >>> simulation_app = SimulationApp()
                    >>> # Do simulation work...
                    >>> simulation_app.close(wait_for_replicator=True)
                    >>>
                    >>> # For immediate exit without cleanup:
                    >>> simulation_app = SimulationApp()
                    >>> simulation_app.close(skip_cleanup=True)
                
        """
    def is_exiting(self) -> bool:
        """
        Check if the simulation application is in the process of exiting.
        
                Returns True if close() has been called and the application is shutting down,
                False if the application is still running normally.
        
                Returns:
                    True if close() was called previously, False otherwise.
        
                Example:
        
                .. code-block:: python
        
                    >>> simulation_app = SimulationApp()
                    >>> simulation_app.is_exiting()
                    False
                    >>> simulation_app.close()
                    >>> simulation_app.is_exiting()
                    True
                
        """
    def is_running(self) -> bool:
        """
        Check if the simulation application is currently running.
        
                Returns True if the application is running and has a valid stage,
                False if the application is stopped or exiting.
        
                Returns:
                    True if the application is running, False otherwise.
        
                Example:
        
                .. code-block:: python
        
                    >>> simulation_app = SimulationApp()
                    >>> simulation_app.is_running()
                    True
                    >>> simulation_app.close()
                    >>> simulation_app.is_running()
                    False
                
        """
    def reset_render_settings(self):
        """
        Reset render settings to those specified in the launch configuration.
        
                Re-applies the rendering settings from the initial configuration.
                This should be used when a new stage is opened and the desired
                render configuration needs to be re-applied.
        
                Example:
        
                .. code-block:: python
        
                    >>> config = {"renderer": "PathTracing", "samples_per_pixel_per_frame": 128}
                    >>> simulation_app = SimulationApp(config)
                    >>> # Open a new stage
                    >>> simulation_app.reset_render_settings()  # Re-apply config settings
                    >>> simulation_app.close()
                
        """
    def run_coroutine(self, coroutine: asyncio.Coroutine, run_until_complete: bool = True) -> asyncio.Task | asyncio.Future | typing.Any:
        """
        Run a coroutine using Kit's asynchronous task engine.
        
                Executes the provided coroutine within Kit's event loop system.
                The Kit's asynchronous task engine runs the event loop every IApp update.
        
                Args:
                    coroutine: The coroutine to execute.
                    run_until_complete: Whether to block and wait for coroutine completion.
        
                Returns:
                    If run_until_complete is True, returns the coroutine result.
                    Otherwise returns an asyncio.Task (from main thread) or asyncio.Future
                    (from other threads).
        
                Raises:
                    Exception: Any exception raised by the coroutine.
        
                Example:
        
                .. code-block:: python
        
                    >>> import asyncio
                    >>> async def my_async_task():
                    ...     await asyncio.sleep(0.1)
                    ...     return "completed"
                    >>>
                    >>> simulation_app = SimulationApp()
                    >>> result = simulation_app.run_coroutine(my_async_task())
                    >>> print(result)
                    completed
                    >>> simulation_app.close()
                
        """
    def set_setting(self, setting: str, value) -> None:
        """
        Set a Carbonite framework setting.
        
                Sets a configuration value in the Carbonite settings system.
                The value type is automatically detected and used for proper setting assignment.
        
                Args:
                    setting: The Carbonite setting path (e.g., "/app/window/width").
                    value: The value to set. Type is automatically detected.
        
                Example:
        
                .. code-block:: python
        
                    >>> simulation_app = SimulationApp()
                    >>> simulation_app.set_setting("/app/window/width", 1920)
                    >>> simulation_app.set_setting("/rtx/rendermode", "PathTracing")
                    >>> simulation_app.close()
                
        """
    def update(self) -> None:
        """
        Step the application forward by one frame.
        
                This is a convenience function that advances the simulation by a single frame,
                updating all systems and rendering.
        
                Example:
        
                .. code-block:: python
        
                    >>> simulation_app = SimulationApp()
                    >>> # Run simulation for 10 frames
                    >>> for _ in range(10):
                    ...     simulation_app.update()
                    >>> simulation_app.close()
                
        """
    @property
    def app(self) -> omni.kit.app.IApp:
        """
        Get the underlying Omniverse Kit application object.
        
                Provides access to the low-level Kit application interface for advanced
                operations and direct framework access.
        
                Returns:
                    The Omniverse Kit application interface object.
        
                Example:
        
                .. code-block:: python
        
                    >>> simulation_app = SimulationApp()
                    >>> app = simulation_app.app
                    >>> app.update()  # Direct app update
                    >>> simulation_app.close()
                
        """
    @property
    def context(self) -> omni.usd.UsdContext:
        """
        Get the current USD context for stage operations.
        
                Provides access to the USD context which manages the current stage
                and USD-related operations.
        
                Returns:
                    The current USD context object.
        
                Example:
        
                .. code-block:: python
        
                    >>> simulation_app = SimulationApp()
                    >>> context = simulation_app.context
                    >>> stage = context.get_stage()
                    >>> print(stage.GetRootLayer().identifier)
                    >>> simulation_app.close()
                
        """
