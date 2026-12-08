import heapq

nilai = [25, 10, 40, 5, 18, 30]

# 1 dan 2. Buat heap kosong lalu masukkan nilai dengan heappush().
print('== heappush ==')
heap = []
for x in nilai:
    heapq.heappush(heap, x)
    print(f'heappush({x:<2}) -> {heap}')

print('Minimum:', heap[0])

# 3. Ambil seluruh elemen menggunakan heappop() sampai heap kosong.
print('\n== heappop ==')
keluar_push = []
while heap:
    x = heapq.heappop(heap)
    keluar_push.append(x)
    print(f'heappop() -> {x:<2} | heap={heap}')

# 4. Urutan elemen yang keluar.
print('Urutan keluar:', keluar_push)

# 5. Ulangi dengan heapify() pada list yang sama.
print('\n== heapify ==')
data = nilai.copy()
heapq.heapify(data)
print('Setelah heapify:', data)

keluar_heapify = []
while data:
    keluar_heapify.append(heapq.heappop(data))

print('Urutan keluar:', keluar_heapify)
print('Hasil sama dengan heappush:', keluar_push == keluar_heapify)
