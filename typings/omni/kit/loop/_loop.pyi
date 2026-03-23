"""
Isaac loop bindings
"""
from __future__ import annotations
__all__: list[str] = ['RunLoopRunner', 'acquire_loop_interface', 'release_loop_interface']
class RunLoopRunner:
    def get_manual_mode(self, name: str = '') -> bool:
        """
                        Gets the manual mode for the run loop.
        
                        Args: 
                            arg0 (:obj:`str`): The name of the run loop. If name is an empty string, all active run loops are set.
        
                        Returns:
                            :obj:`bool`: True if manual mode is enabled, false otherwise.
        """
    def get_manual_step_size(self, name: str = '') -> float:
        """
                        Gets dt for run loop.
        
                        Args: 
                            arg0 (:obj:`str`): The name of the run loop. If name is an empty string, all active run loops are set.
        
                        Returns:
                            :obj:`double`: The dt value for the run loop.
        """
    def set_manual_mode(self, enabled: bool = 'True', name: str = '') -> None:
        """
                        Sets dt for run loop.
        
                        Args: 
                            arg0 (:obj:`bool`): Set to true to enable manual mode.
        
                            arg1 (:obj:`str`): The name of the run loop. If name is an empty string, all active run loops are set.
        """
    def set_manual_step_size(self, dt: float = '0.01667', name: str = '') -> None:
        """
                        Sets dt for run loop.
        
                        Args: 
                            arg0 (:obj:`double`): The dt value to set to.
        
                            arg1 (:obj:`str`): The name of the run loop. If name is an empty string, all active run loops are set.
        """
def acquire_loop_interface(plugin_name: str = None, library_path: str = None) -> RunLoopRunner:
    ...
def release_loop_interface(arg0: RunLoopRunner) -> None:
    ...
