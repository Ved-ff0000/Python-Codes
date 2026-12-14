class Queue:
	def __init__(self):
		self.items = []

	def enqueue(self, value):
		self.items.append(value)

	def dequeue(self):
		if not self.items:
			print("Queue is empty")
			return
		value = self.items[0]
		for i in range(1, len(self.items)):
			self.items[i - 1] = self.items[i]
		self.items.pop()
		print("Removed:", value)

	def remove_at(self, index):
		if index < 0 or index >= len(self.items):
			print("Invalid index")
			return
		value = self.items[index]
		for i in range(index + 1, len(self.items)):
			self.items[i - 1] = self.items[i]
		self.items.pop()
		print("Removed:", value)

	def display(self):
		if self.items:
			print("Queue:", *self.items)
		else:
			print("Queue is empty")

	def front(self):
		if self.items:
			print("Front:", self.items[0])
		else:
			print("Queue is empty")


queue = Queue()
n = int(input("Number of operations: "))


