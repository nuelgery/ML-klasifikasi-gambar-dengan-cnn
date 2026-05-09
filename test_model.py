from model import create_simple_cnn

def test_cnn_build():
    model = create_simple_cnn()
    # Pipeline akan mengecek apakah model berhasil dibuat (tidak kosong)
    assert model is not None
    # Pipeline mengecek apakah layer berhasil ditambahkan
    assert len(model.layers) > 0