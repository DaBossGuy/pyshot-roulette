{ pkgs }: {
  deps = [
    pkgs.mkinitcpio-nfs-utils
    pkgs.replitPackages.prybar-python310
    pkgs.replitPackages.stderred
  ];
}