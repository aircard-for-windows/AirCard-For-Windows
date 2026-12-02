# AirCard for Windows (`1.2.4`)

Desktop utility for crafting and syncing custom Apple Wallet pass skins (`.passthm`) on Windows without modifying system files or requiring a jailbreak.

<p align="center">
 <img width="617" height="324" alt="images1" src="https://github.com/user-attachments/assets/ba9ce307-9d0f-441d-a436-44f40de92ebd" />
<img width="617" height="324" alt="images2" src="https://github.com/user-attachments/assets/02548de5-2e5a-41ef-838c-5fb55d9e1b7d" />


## Core Capabilities

| Module | Purpose |
| --- | --- |
| **Pass Cropper** | Aligns strip, icon, and background artwork to Wallet aspect ratios |
| **Theme Packer** | Builds `.passthm` bundles with custom leather, matte, or metal textures |
| **Device Sync** | Transfers pass themes over paired USB or local Wi-Fi trust sessions |
| **Restore Point** | Saves original card artwork before applying a new skin |
<img width="1280" height="720" alt="images4" src="https://github.com/user-attachments/assets/178fcc2d-7c95-4cad-9948-9e25c4a7392a" />
<img width="399" height="501" alt="images5" src="https://github.com/user-attachments/assets/e6bec288-b3cb-45ae-8303-1a9694daf8dd" />

## Quick Workflow

1. Extract `AirCard-1.2.4-Windows.zip` into a local folder and launch `aircard.exe`.
2. Load a base pass image, adjust the crop frame, and export a `.passthm` preset.
3. Validate pass JSON dimensions locally before syncing:

```bash
python -m aircard_pass.validator configs/pass_layout.json
```

## Interface Previews

<table>
  <tr>
<img width="728" height="274" alt="images6" src="https://github.com/user-attachments/assets/fd32f7b3-0a85-4731-9f45-be65bcb94536" />

</table>

> [!NOTE]
> Works strictly with visual pass skins and layout presets; no jailbreak or system partition changes are needed.
