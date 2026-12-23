# Copyright (c) 2026 Kou Moriyama
# SPDX-License-Identifier: Apache-2.0

import threading

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class ChatClient(Node):

    def __init__(self):
        super().__init__('chat_client')

        # メッセージを送信するPublisher
        self.publisher_ = self.create_publisher(
            String,
            'chat',
            10
        )

        # メッセージを受信するSubscriber
        self.subscription = self.create_subscription(
            String,
            'chat',
            self.listener_callback,
            10
        )

        self.get_logger().info('チャットを開始しました。/exit で終了します。')

    # メッセージを受信したときに実行する関数
    def listener_callback(self, msg):
        print(f'\n受信: {msg.data}', flush=True)


    # キーボードからメッセージを入力する関数
    def input_loop(self):
        while rclpy.ok():
            try:
                text = input('> ')
            except EOFError:
                break

            if text == '/exit':
                rclpy.shutdown()
                break

            if text.strip():
                msg = String()
                msg.data = text
                self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    node = ChatClient()

    # 入力処理を別スレッドで実行する
    input_thread = threading.Thread(
        target=node.input_loop,
        daemon=True
    )
    input_thread.start()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            rclpy.shutdown()

        node.destroy_node()


if __name__ == '__main__':
    main()
