# =============================================================================
# File: flake.nix
#
# agda-paper-kit: the development shell.
#
# `nix develop` gives every tool this repository's checks and its plan use,
# each pinned by flake.lock, so a machine with Nix and nothing else runs them:
#
#   +  Python 3.13 (`python313`), named by its minor version so that moving
#      the nixpkgs pin cannot change it unseen.  The tools this repository
#      will hold are written for the standard library alone, and the Python
#      that runs them is pinned with them: a test can pass under one minor
#      version and fail under another.  3.13 is the default python3 of
#      nixos-25.11, so the binary cache has it, and it is above the plan
#      engine's floor of 3.11.
#   +  GNU make, git (the layout tests read the tracked files) and gh (the
#      plan's populate and update talk to GitHub through it).
#   +  The plan engine, williamdemeo/github-project, as a flake input: its
#      package puts gh-project-lint, gh-project-populate and
#      gh-project-update on PATH, where the Makefile finds them.  It is
#      pinned by flake.lock, never copied into this tree, and it follows this
#      flake's nixpkgs, so one nixpkgs and one Python serve both.  Its build
#      runs its own tests.  Move it deliberately, with
#      `nix flake update github-project`.
#
# This flake re-exports none of the engine's apps: the apps of this
# repository will be its own tools, and `nix run` of it must never run the
# plan engine by mistake.
# =============================================================================
{
  description = "agda-paper-kit: tools for a paper and its Agda companion";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-25.11";
    github-project = {
      url = "github:williamdemeo/github-project";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs = { self, nixpkgs, github-project }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems
        (system: f system nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (system: pkgs: {
        default = pkgs.mkShell {
          name = "agda-paper-kit";
          packages = [
            pkgs.python313
            pkgs.gnumake
            pkgs.git
            pkgs.gh
            github-project.packages.${system}.gh-project-engine
          ];
        };
      });
    };
}
