
# Copyright (c) 2026 Kou Moriyama
# SPDX-License-Identifier: Apache-2.0

import threading
import time
from datetime import datetime

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class ChatClient(Node):

    def __init__(self, username):
        super().__init__('chat_client')

        self.username = username
        self.join_announced = False
        self.leaving = False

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

        # 起動から1秒後に参加通知を送る
        self.join_timer = self.create_timer(
            1.0,
            self.announce_join
        )

    # 通知メッセージを送信する
    def send_notice(self, message):
        timestamp = datetime.now().strftime('%H:%M:%S')

        msg = String()
        msg.data = (
            f'[{timestamp}] [通知] '
            f'{self.username} さんが{message}'
        )

        self.publisher_.publish(msg)

    # 参加通知
    def announce_join(self):
        if self.join_announced or self.leaving:
            return

        self.join_announced = True
        self.join_timer.cancel()

        self.send_notice('参加しました')

    # 退出通知
    def announce_leave(self):
        if self.leaving:
            return

        # 参加通知がまだの場合は先に送信
        if not self.join_announced:
            self.join_timer.cancel()
            self.join_announced = True
            self.send_notice('参加しました')

        self.leaving = True
        self.send_notice('退出しました')

        # 通知が届く時間を確保
        time.sleep(0.3)

    # メッセージを受信したときに実行する関数
    def listener_callback(self, msg):
        # 自分のチャットメッセージは表示しない
        own_marker = f'] {self.username}: '

        if own_marker in msg.data:
            return

        # 現在の入力行を消す
        print('\r\033[2K', end='', flush=True)

        # 相手のメッセージを表示
        print(msg.data, flush=True)

        # 入力欄を再表示
        print(f'{self.username}> ', end='', flush=True)

    # キーボードからメッセージを入力する関数
    def input_loop(self):
        while rclpy.ok():
            try:
                text = input(f'{self.username}> ')
            except EOFError:
                break

            if text == '/exit':
                self.announce_leave()
                rclpy.shutdown()
                break

            if text.strip():
                # 送信時刻を取得
                timestamp = datetime.now().strftime('%H:%M:%S')

                # 名前・時刻・本文をまとめて送信
                msg = String()
                msg.data = f'[{timestamp}] {self.username}: {text}'

                self.publisher_.publish(msg)

                # 自分の画面にも表示
                print(msg.data, flush=True)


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
