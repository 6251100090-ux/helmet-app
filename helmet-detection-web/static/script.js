// ========== Xử lý ảnh ==========
async function uploadImage() {
    const file = document.getElementById("imageInput").files[0];
    if (!file) return alert("Chọn ảnh trước!");

    const formData = new FormData();
    formData.append("image", file);

    const res = await fetch("/detect_image", {
        method: "POST",
        body: formData
    });

    const blob = await res.blob();
    document.getElementById("imageResult").src = URL.createObjectURL(blob);
}


// ========== Xử lý video ==========
async function uploadVideo() {
    const file = document.getElementById("videoInput").files[0];
    if (!file) return alert("Chọn video trước!");

    const formData = new FormData();
    formData.append("video", file);

    const res = await fetch("/detect_video", {
        method: "POST",
        body: formData
    });

    const blob = await res.blob();
    document.getElementById("videoResult").src = URL.createObjectURL(blob);
}


// ========== CAMERA TRỰC TIẾP ==========
let stream;

async function startCamera() {
    stream = await navigator.mediaDevices.getUserMedia({ video: true });
    document.getElementById("liveCam").srcObject = stream;
}

function stopCamera() {
    if (stream) {
        stream.getTracks().forEach(track => track.stop());
    }
}
