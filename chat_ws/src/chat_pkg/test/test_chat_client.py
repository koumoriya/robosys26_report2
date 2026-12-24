# Copyright (c) 2026 Kou Moriyama
# SPDX-License-Identifier: Apache-2.0

import time

from chat_pkg.chat_client import ChatClient
import pytest
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


@pytest.fixture(scope='module', autouse=True)
def ros_context():
    rclpy.init()
    yield
    if rclpy.ok():
        rclpy.shutdown()


def spin_until(nodes, condition, timeout=3.0):
    deadline = time.monotonic() + timeout

    while time.monotonic() < deadline:
        if condition():
            return True

        for node in nodes:
            rclpy.spin_once(node, timeout_sec=0.05)

    return condition()


def test_client_receives_message_from_other_user(capsys):
    client = ChatClient('A')
    client.join_timer.cancel()

    sender = Node('test_sender')
    publisher = sender.create_publisher(
        String,
        'chat',
        10
    )

    try:
        assert spin_until(
            [client, sender],
            lambda: publisher.get_subscription_count() > 0
        )

        msg = String()
        msg.data = '[12:00:00] B: hello'
        publisher.publish(msg)

        for _ in range(10):
            rclpy.spin_once(client, timeout_sec=0.05)

        output = capsys.readouterr().out
        assert '[12:00:00] B: hello' in output

    finally:
        client.destroy_node()
        sender.destroy_node()


def test_client_sends_notification():
    client = ChatClient('A')
    client.join_timer.cancel()

    receiver = Node('test_receiver')
    received = []

    receiver.create_subscription(
        String,
        'chat',
        lambda msg: received.append(msg.data),
        10
    )

    try:
        assert spin_until(
            [client, receiver],
            lambda: receiver.count_publishers('chat') > 0
        )

        client.send_notice('参加しました')

        assert spin_until(
            [client, receiver],
            lambda: len(received) > 0
        )

        assert '[通知] A さんが参加しました' in received[0]

    finally:
        client.destroy_node()
        receiver.destroy_node()


def test_client_does_not_display_own_message(capsys):
    client = ChatClient('A')
    client.join_timer.cancel()

    try:
        msg = String()
        msg.data = '[12:00:00] A: hello'

        client.listener_callback(msg)

        output = capsys.readouterr().out
        assert output == ''

    finally:
        client.destroy_node()
