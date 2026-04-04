# Instructions for Fetching Missing Files from Cluster

**IMPORTANT**: This file contains NO credentials. Credentials should be stored securely and never committed to version control.

## Essential Files to Retrieve

### 1. Force Field Parameters (CGenFF)
- `toppar/CNF.itp` - CNFD topology parameters  
- `toppar/forcefield.itp` - CHARMM36m force field
- Other `.itp` files for lipids (POPC.itp, POPE.itp, CHL1.itp, PSM.itp)

### 2. Simulated Tempering Input Files
- GROMACS `.mdp` files for ST-eUS simulations
- Files containing temperature ladder parameters

### 3. Initial System Files
- Complete `.top` topology file with all includes
- Initial `.gro` coordinate files for each replica

## SSH Connection Details
Contact the corresponding author for cluster access credentials.

## Retrieval Commands (Generic)
```bash
# After establishing SSH connection
cd /path/to/cnfd_project/gromacs/

# Archive essential files (excluding large trajectories)
tar -czf cnfd_essentials.tar.gz \
    toppar/CNF.itp \
    toppar/forcefield.itp \
    toppar/*.itp \
    *.mdp \
    *.top \
    *.gro \
    --exclude="*.xtc" --exclude="*.trr"

# Download via SCP (from local machine)
# scp username@cluster:/path/cnfd_essentials.tar.gz .
```

## File Organization
After downloading, place files in:
- ITP files: `inputs/topologies/`
- MDP files: `inputs/gromacs/`
- Structure files: `inputs/structures/`