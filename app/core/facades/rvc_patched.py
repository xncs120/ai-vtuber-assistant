import os
from ..configs import configs
from rvc_python.infer import RVCInference

class RVCPatched:
    def __init__(self, model_name: str = "Tamamo", device: str = "cuda:0"):
        # Monkey patch torch.load to disable weights_only (PyTorch 2.6+)
        import torch
        _original_torch_load = torch.load
        def patched_torch_load(*args, **kwargs):
            if "weights_only" not in kwargs:
                kwargs["weights_only"] = False
            return _original_torch_load(*args, **kwargs)
        torch.load = patched_torch_load
        # ===============================================================

        self.model_name = model_name
        self.model_path = os.path.join(configs.APP_STORAGE_DIR, "rvc_models", self.model_name, "model.pth")
        self.index_path = os.path.join(configs.APP_STORAGE_DIR, "rvc_models", self.model_name, "model.index")

        self.rvc = RVCInference(
            models_dir="rvc_models",
            device=device,
            model_path=self.model_path,
            index_path=self.index_path
        )

    def set_params(
        self,
        f0method="rmvpe",
        f0up_key=0,
        index_rate=0.5,
        filter_radius=3,
        resample_sr=48000,
        rms_mix_rate=1,
        protect=0.33
    ):
        self.rvc.set_params(
            f0method=f0method,
            f0up_key=f0up_key,
            index_rate=index_rate,
            filter_radius=filter_radius,
            resample_sr=resample_sr,
            rms_mix_rate=rms_mix_rate,
            protect=protect
        )

    def clone_speech(self, input_path: str, output_path: str):
        folder_path = os.path.join(configs.APP_STORAGE_DIR, "tts", self.model_name)
        os.makedirs(folder_path, exist_ok=True)

        output_path = os.path.join(folder_path, f"{output_path}.wav")

        self.rvc.infer_file(input_path, output_path)

        return output_path