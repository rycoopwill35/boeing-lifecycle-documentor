# Boeing Lifecycle Documentor

### Changes in direction

Instead of writing kiro steering files specifically for the xen repository, and mapping the kiro files to each file/folder in the repository structure, we have shifted to a more repo-agnostic approach that will preserve the requirements the Boeing team has described to us.

### scope

- **Reusable repository setup:** Provide shared instructions, configurable source scope, and consistent documentation templates.
- **Review and coverage checks:** Identify missing links, undocumented behavior, assumptions, and unresolved questions.

The project will live as a python package that can be installed on a repository, then it runs the structure setup.

### Example run

Ideally, a user will be able to install the package via pypi or pip, and then run the start cli command for the package. This will setup the repository with the .kiro/steering, and test_specifications will be where the documentation is output. The package will read and understand the repository appropriately while maintaining its templates for proper structure.

Ive put the useful links below that we have been referencing

https://github.com/unikraft/unikraft/
https://github.com/unikraft/unikraft/tree/staging/plat/xen/x86
https://gitlab.com/xen-project/fusa/test_specifications
https://gitlab.com/xen-project/fusa/test_specifications/-/tree/master/domain_creation_and_runtime/domain_fully_emulated_resources/arm64/time?ref_type=heads
https://gitlab.com/xen-project/fusa/test_specifications/-/tree/master/domain_creation_and_runtime?ref_type=heads
