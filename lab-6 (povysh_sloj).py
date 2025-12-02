#повышенная сложность
#№1
import matplotlib.pyplot as plt

lines = [[[5,1], [8,3], [8,6], [7,9], [6,7], [4,7], [3,9], [2,6], [2,3], [5,1]],
    [[5,3], [4,4], [6,4], [5,3], [5,2]],
    [[4,3], [4,2], [6,2], [6,3]],
    [[1,5], [3,4], [1,4]],
    [[3,4], [1,3]],
    [[9,5], [7,4], [9,4]],
    [[7,4], [9,3]]]

squares = [[[4,5], [4,6], [3,6], [3,5], [4,5]],
    [[6,5], [7,5], [7,6], [6,6], [6,5]]]

fig, ax = plt.subplots(figsize=(8, 8))

for line in lines:
    x, y = zip(*line)
    ax.plot(x, y, 'orange', linewidth=2)

for square in squares:
    x, y = zip(*square)
    ax.fill(x, y, 'blue')

ax.set_aspect('equal')
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)

plt.show()

#№2
import tensorflow as tf
import matplotlib.pyplot as plt

fashion_mnist = tf.keras.datasets.fashion_mnist
(train_images, train_labels), (test_images, test_labels) = fashion_mnist.load_data()

class_names = ['Футболка', 'Брюки', 'Свитер', 'Платье', 'Пальто', 'Сандалии', 'Рубашка', 'Кроссовки', 'Сумка', 'Ботильоны']

train_images = train_images / 255.0
test_images = test_images / 255.0

model = tf.keras.Sequential([
    tf.keras.layers.Flatten(input_shape=(28, 28)),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dense(10)
])

model.compile(optimizer='adam',
              loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True),
              metrics=['accuracy'])

model.fit(train_images, train_labels, epochs=5)

plt.figure(figsize=(10,10))
for i in range(25):
    plt.subplot(5,5,i+1)
    plt.xticks([])
    plt.yticks([])
    plt.imshow(train_images[i], cmap='gray')
    plt.xlabel(class_names[train_labels[i]])
plt.show()
