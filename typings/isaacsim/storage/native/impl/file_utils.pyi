from __future__ import annotations
import asyncio as asyncio
import carb as carb
import concurrent as concurrent
from isaacsim.storage.native.nucleus import get_assets_root_path_async
import os as os
from pxr import Sdf
from pxr import UsdUtils
__all__: list[str] = ['Sdf', 'UsdUtils', 'asyncio', 'carb', 'concurrent', 'count_asset_references', 'find_absolute_paths_in_usds', 'find_external_references', 'find_files_recursive', 'find_filtered_files', 'find_filtered_files_async', 'find_missing_references', 'get_assets_root_path_async', 'get_stage_references', 'is_absolute_path', 'is_local_path', 'is_mdl_file', 'is_path_external', 'is_valid_usd_file', 'layer_has_missing_references', 'os', 'path_dirname', 'path_exists', 'path_join', 'path_relative', 'prim_has_missing_references', 'prim_spec_has_missing_references', 'resolve_asset_path_async']
def count_asset_references(base_path):
    """
    Get reference counts for all assets in a base path.
    
        Args:
            base_path: Base path to search for assets.
    
        Returns:
            Dictionary mapping asset paths to their reference counts, sorted by count.
        
    """
def find_absolute_paths_in_usds(base_path):
    """
    Check for absolute paths in USD files.
    
        Args:
            base_path: Base path to search for USD files.
    
        Returns:
            Dictionary mapping file paths to lists of absolute references they contain.
        
    """
def find_external_references(base_path):
    """
    Check for external references in USD files.
    
        Args:
            base_path: Base path to search for USD files.
    
        Returns:
            Dictionary mapping file paths to lists of external references they contain.
        
    """
def find_files_recursive(abs_path, filter_fn = ...):
    """
    Recursively list all files under given path(s) that match the filter function.
    
        Args:
            abs_path: List of absolute paths to search.
            filter_fn: Filter function that takes a path and returns boolean indicating if path should be included.
    
        Returns:
            List of file paths that match the filter criteria.
        
    """
def find_filtered_files(abs_paths: typing.List[str], max_depth: int = None, filepath_excludes: typing.List[str] = list(), filter_patterns: typing.List[str] = list(), match_all: bool = False) -> set:
    """
    Find and filter USD files recursively with optional depth and pattern constraints.
    
        Traverses directory trees starting from the provided absolute paths to discover valid USD files.
        Supports recursive search with configurable depth limits, filepath exclusion patterns,
        and regex-based filtering. Uses Omniverse client for robust file system operations
        across local and remote paths.
    
        Args:
            abs_paths: List of absolute directory or file paths to search. Supports local paths and omniverse:// URLs.
            max_depth: Maximum recursion depth for directory traversal. If None, searches
                without depth limit. Depth 0 means current directory only.
            filepath_excludes: List of strings that, if found in a filepath, will exclude
                that file from results. Commonly used to exclude directories like ".thumbs".
            filter_patterns: List of regex pattern strings to filter discovered filepaths.
                Patterns are applied to the full absolute filepath.
            match_all: Controls regex pattern matching behavior. If True, all patterns in
                filter_patterns must match for a file to be included. If False, any single
                pattern match includes the file.
    
        Returns:
            Set of absolute paths to valid USD files that match all filtering criteria.
    
        Example:
    
        .. code-block:: python
    
            # Find USD files in Isaac environments with depth limit
            >>> paths = ["/Isaac/Environments", "/Isaac/Samples"]
            >>> usd_files = find_filtered_files(
            ...     abs_paths=paths,
            ...     max_depth=2,
            ...     filepath_excludes=[".thumbs"],
            ... )
    
            # Find files matching specific patterns (any pattern)
            >>> filtered_files = find_filtered_files(
            ...     abs_paths=["/Isaac/Samples"],
            ...     filter_patterns=["carter", "navigation"],
            ...     match_all=False,
            ... )
    
            # Find files matching all patterns
            >>> strict_filtered = find_filtered_files(
            ...     abs_paths=["/Isaac/Samples"],
            ...     filter_patterns=["robot", "demo"],
            ...     match_all=True,
            ... )
        
    """
async def find_filtered_files_async(root_path: str, filter_patterns: typing.List[str] = list(), match_all: bool = False, filepath_excludes: typing.List[str] = list(), max_depth: int = None) -> set:
    """
    Asynchronously find and filter USD files recursively with optional depth and pattern constraints.
    
        This is an async wrapper around find_filtered_files that uses a thread pool executor
        to avoid blocking the main thread. Results are returned as a set for automatic deduplication.
    
        Args:
            root_path: Root directory or file path to traverse. Can be local, file://, or omniverse://.
            filter_patterns: Optional list of regex patterns to filter filepaths.
            match_all: If True, all patterns must match. If False, any pattern can match.
            filepath_excludes: List of substrings that should not be present in filepaths.
            max_depth: Maximum directory depth to traverse. None means unlimited depth.
    
        Returns:
            A set of absolute paths to USD files discovered during traversal.
        
    """
def find_missing_references(base_path):
    """
    Check for missing references in USD files.
    
        Args:
            base_path: Base path to search for USD files.
        
    """
def get_stage_references(stage_path, resolve_relatives = True):
    """
    List all references in a USD stage.
    
        Args:
            stage_path: Path to the USD stage.
            resolve_relatives: If True, resolve all relative paths to absolute.
    
        Returns:
            List of path strings to referenced assets.
        
    """
def is_absolute_path(path):
    """
    Check if a path is absolute, including Omniverse URLs.
    
        Args:
            path: Path string to check.
    
        Returns:
            Boolean indicating if path is absolute.
        
    """
def is_local_path(path: str) -> bool:
    """
    Check if a path is local vs online (omniverse://, https://, etc.).
    
        This function determines whether a given path points to an offline resource
        that can be accessed without network connectivity.
    
        Args:
            path: The file path to check.
    
        Returns:
            True if the path is local filesystem, False if online (omniverse://, https://, etc.).
    
        Example:
    
        .. code-block:: python
    
            >>> is_local_path("/home/user/file.usd")
            True
            >>> is_local_path("omniverse://server/path/file.usd")
            False
        
    """
def is_mdl_file(item):
    """
    Check if a path is an MDL file.
    
        Args:
            item: Path to check.
    
        Returns:
            Boolean indicating if the path is an MDL file.
        
    """
def is_path_external(path, base_path):
    """
    Check if a path is external to a base path.
    
        Args:
            path: Path to check.
            base_path: Base path to compare against.
    
        Returns:
            Boolean indicating if path is external to base_path.
    
        Raises:
            Exception: If there's an error comparing the paths.
        
    """
def is_valid_usd_file(item, excludes):
    """
    Check if a path is a USD file and doesn't contain excluded substrings.
    
        Args:
            item: Path to check.
            excludes: List of substrings that should not be present in the path.
    
        Returns:
            Boolean indicating if the path is a valid USD file.
        
    """
def layer_has_missing_references(layer_identifier):
    """
    Check if a layer has any missing references.
    
        Args:
            layer_identifier: Identifier for the layer to check.
    
        Returns:
            Boolean indicating if the layer has missing references.
        
    """
def path_dirname(path):
    """
    URL friendly version of os.path.dirname.
    
        Args:
            path: Path to get the directory name from.
    
        Returns:
            Directory path string.
        
    """
def path_exists(path):
    """
    Check if a path exists.
    
        Args:
            path: Path to check.
    
        Returns:
            Boolean indicating if the path exists.
        
    """
def path_join(base, name):
    """
    Join two path components intelligently handling Omniverse URLs.
    
        Args:
            base: Base path, can be local or Omniverse URL.
            name: Path component to append to the base.
    
        Returns:
            Joined path string.
    
        Example:
    
        .. code-block:: python
    
            >>> path_join("omniverse://server/folder", "file.usd")
            'omniverse://server/folder/file.usd'
            >>> path_join("/local/path", "file.usd")
            '/local/path/file.usd'
        
    """
def path_relative(path, start):
    """
    URL friendly version of os.path.relpath.
    
        Args:
            path: Path to make relative.
            start: Start path to make the path relative to.
    
        Returns:
            Relative path string.
    
        Raises:
            ValueError: If URL scheme or domain doesn't match.
        
    """
def prim_has_missing_references(prim):
    """
    Check if a prim has any missing references.
    
        Args:
            prim: Prim to check.
    
        Returns:
            Boolean indicating if the prim has missing references.
        
    """
def prim_spec_has_missing_references(prim_spec):
    """
    Check if a prim specification has any missing references.
    
        Args:
            prim_spec: Prim specification to check.
    
        Returns:
            Boolean indicating if the prim specification has missing references.
        
    """
async def resolve_asset_path_async(original_path: str) -> str | None:
    """
    Resolve asset path by checking original location and fallback to assets root.
    
        This function attempts to resolve a given asset path by first checking if it exists
        in its original location. If not found, it constructs an alternate path using the
        Isaac Sim assets root path and checks if that exists instead.
    
        Args:
            original_path: The original asset path to resolve.
    
        Returns:
            The resolved path if found, None otherwise.
            Returns the path that exists (either original or assets root based), or None if neither exists.
    
        Raises:
            Exception: May raise exceptions from path_exists or get_assets_root_path_async calls.
    
        Example:
    
        .. code-block:: python
    
            >>> path = await resolve_asset_path_async("/Isaac/Environments/Grid/default_environment.usd")
            >>> print(path)
            /path/to/assets/Isaac/Environments/Grid/default_environment.usd
            >>>
            >>> invalid_path = await resolve_asset_path_async("/nonexistent/file.usd")
            >>> print(invalid_path)
            None
        
    """
