import math
import random
import matplotlib.pyplot as plt

data = [
    [1, 2],
    [1.5, 1.8],
    [5, 8],
    [8, 8],
    [1, 0.6],
    [9, 11],
    [8, 2],
    [10, 2],
    [9, 3]
]

# Menghitung jarak Euclidean
def euclidean_distance(point1, point2):
    total = 0

    # Menghitung selisih setiap dimensi
    for i in range(len(point1)):
        total += (point1[i] - point2[i]) ** 2

    return math.sqrt(total)


# Memilih centroid awal secara acak
def initialize_centroids(data, k):

    # Mengambil k data secara acak
    centroids = random.sample(data, k)

    return centroids


# Menentukan data masuk ke cluster mana
def assign_clusters(data, centroids):

    # Membuat list cluster kosong
    clusters = [[] for _ in range(len(centroids))]

    # Mengecek setiap titik data
    for point in data:

        distances = []

        # Menghitung jarak titik ke setiap centroid
        for centroid in centroids:
            distance = euclidean_distance(point, centroid)
            distances.append(distance)

        # Ambil jarak terkecil
        min_distance = min(distances)

        # Cari index centroid terdekat
        cluster_index = distances.index(min_distance)

        # Masukkan data ke cluster tersebut
        clusters[cluster_index].append(point)

    return clusters


# Menghitung Centroid Baru dengan rata-rata dari semua anggota cluster
def calculate_new_centroids(clusters):

    new_centroids = []

    # Proses setiap cluster
    for cluster in clusters:

        centroid = []

        # Mengecek setiap dimensi
        for dimension in range(len(cluster[0])):

            total = 0

            # Menjumlahkan seluruh nilai
            for point in cluster:
                total += point[dimension]

            # Menghitung rata-rata
            mean = total / len(cluster)

            centroid.append(mean)

        new_centroids.append(centroid)

    return new_centroids


# Cek apakah centroid lama dan baru sama, jika iya, maka iterasi berhenti
def centroids_same(old_centroids, new_centroids):

    for i in range(len(old_centroids)):

        for j in range(len(old_centroids[i])):

            if old_centroids[i][j] != new_centroids[i][j]:
                return False

    return True


# hasil clustering menggunakan matplotlib
def visualize_clusters(clusters, centroids):

    colors = ['red', 'blue', 'green', 'purple', 'orange']

    # Menampilkan setiap cluster
    for i, cluster in enumerate(clusters):

        x_values = []
        y_values = []

        # Ambil koordinat x dan y
        for point in cluster:
            x_values.append(point[0])
            y_values.append(point[1])

        # Scatter plot cluster
        plt.scatter(
            x_values,
            y_values,
            color=colors[i],
            label=f'Cluster {i+1}'
        )

    # Menampilkan centroid
    centroid_x = []
    centroid_y = []

    for centroid in centroids:
        centroid_x.append(centroid[0])
        centroid_y.append(centroid[1])

    plt.scatter(
        centroid_x,
        centroid_y,
        color='black',
        marker='X',
        s=200,
        label='Centroid'
    )

    # Judul dan label
    plt.title("Hasil Clustering K-Means")
    plt.xlabel("X")
    plt.ylabel("Y")

    plt.legend()
    plt.grid(True)

    plt.show()


# Algoritma K-Means
def k_means(data, k, max_iterations=100):

    # Step 1:
    # Pilih centroid awal
    centroids = initialize_centroids(data, k)

    print("Centroid Awal:", centroids)

    # Melakukan iterasi
    for iteration in range(max_iterations):

        print(f"\n==============================")
        print(f"ITERASI {iteration + 1}")
        print(f"==============================")

        # Step 2:
        # Assign data ke cluster terdekat
        clusters = assign_clusters(data, centroids)

        # Menampilkan isi cluster
        for i, cluster in enumerate(clusters):
            print(f"\nCluster {i+1}")
            for point in cluster:
                print(point)

        # Step 3:
        # Hitung centroid baru
        new_centroids = calculate_new_centroids(clusters)

        print("\nCentroid Baru:")
        for centroid in new_centroids:
            print(centroid)

        # Step 4:
        # Cek apakah centroid berubah
        if centroids_same(centroids, new_centroids):

            print("\nCentroid sudah stabil.")
            break

        # Update centroid
        centroids = new_centroids

    return clusters, centroids


# Main Program
# Jumlah cluster
k = 2

# Menjalankan K-Means
clusters, final_centroids = k_means(data, k)

print("Hasil Akhir")
for i, cluster in enumerate(clusters):

    print(f"\nCluster {i+1}:")

    for point in cluster:
        print(point)

print("\nFinal Centroids:")

for centroid in final_centroids:
    print(centroid)

# Visualisasi
visualize_clusters(clusters, final_centroids)