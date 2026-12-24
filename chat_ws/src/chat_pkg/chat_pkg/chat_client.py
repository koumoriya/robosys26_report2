# Copyright (c) 2026 Kou Moriyama
# SPDX-License-Identifier: Apache-2.0

import threading

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class ChatClient(Node):

    def __init__(self, username):
        super().__init__('chat_client')

        self.username = username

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

        self.get_logger().info(
            f'{self.username} としてチャットを開始しました。'
        )

    # メッセージを受信したときに実行する関数
    def listener_callback(self, msg):
        # 自分が送信したメッセージは表示しない
        own_prefix = f'{self.username}: '

        if msg.data.startswith(own_prefix):
            return

        # 現在の入力行を消す
        print('\r\033[2K', end='', flush=True)

        # 相手のメッセージを表示
        print(msg.data, flush=True)

        # 新しい入力欄を表示
        print(f'{self.username}> ', end='', flush=True)

    # キーボードからメッセージを入力する関数
    def input_loop(self):
        while rclpy.ok():
            try:
                text = input(f'{self.username}> ')
            except EOFError:
                break

            if text == '/exit':
                rclpy.shutdown()
                break

            if text.strip():
                msg = String()
                msg.data = f'{self.username}: {text}'
                self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    # 起動時にユーザー名を入力
    username = input('名前を入力してください: ').strip()

    if not username:
        username = '匿名'

    node = ChatClient(username)

    # 入力処理を別スレッドで実行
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