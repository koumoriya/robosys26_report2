# ROS 2 Chat Application

## 概要

`chat_pkg` は、ROS 2のTopic通信を利用した複数人向けのチャットアプリケーションです。

各参加者がチャットノードを起動することで、同じTopicを通じてリアルタイムにメッセージを送受信できます。

## 主な機能

- 複数人でのメッセージ送受信
- 起動時のユーザー名設定
- メッセージの送信時刻表示
- 参加時と退出時の通知
- 自分が送信したメッセージの重複表示防止
- `/exit` によるチャット終了

## 動作環境

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3

## インストール

リポジトリを取得します。

```bash
$ git clone https://github.com/koumoriya/robosys26_report2.git
$ cd robosys26_report2/chat_ws
```

ROS 2の環境を読み込みます。

```bash
$ source /opt/ros/jazzy/setup.bash
```

依存関係をインストールします。

```bash
$ rosdep update
$ rosdep install --from-paths src --ignore-src --rosdistro jazzy -r -y
```

## ビルド

次のコマンドでパッケージをビルドします。

```bash
$ colcon build --packages-select chat_pkg
```

ビルドが完了したら、環境を読み込みます。

```bash
$ source install/setup.bash
```

## 使用方法

チャットに参加するには、ターミナルで次のコマンドを実行します。

```bash
$ ros2 run chat_pkg chat_client
```

起動すると、ユーザー名の入力を求められます。

```text
名前を入力してください: A
```

ユーザー名を入力するとチャットが開始されます。

複数人で利用する場合は、別のターミナルを開き、それぞれのターミナルでROS 2とワークスペースの環境を読み込んでから、同じコマンドを実行します。

```bash
$ source /opt/ros/jazzy/setup.bash
$ source ~/robosys26_report2/chat_ws/install/setup.bash
$ ros2 run chat_pkg chat_client
```

各参加者が異なるユーザー名を設定することで、送信者を区別できます。

## 操作方法

チャット画面で文章を入力してEnterキーを押すと、メッセージを送信できます。

送信したメッセージには時刻とユーザー名が表示されます。

表示例：

```text
A> こんにちは
[16:30:05] A: こんにちは
```

他の参加者の画面には、送信者の名前と時刻を付けてメッセージが表示されます。

参加者がチャットに参加した場合や退出した場合には、通知が表示されます。

チャットを終了するときは、次のコマンドを入力します。

```text
/exit
```

## ROS 2通信仕様

パッケージ名：`chat_pkg`

ノード名：`chat_client`

使用するTopic名：`/chat`

メッセージ型：`std_msgs/msg/String`

| 通信方式 | Topic名 | メッセージ型 |
|---|---|---|
| Publisher | `/chat` | `std_msgs/msg/String` |
| Subscriber | `/chat` | `std_msgs/msg/String` |

### ノードの機能

`chat_client` ノードは、PublisherとSubscriberの両方を持っています。

Publisherは、ユーザーが入力したメッセージや参加・退出通知を `/chat` に送信します。

Subscriberは、同じTopicに送信された他の参加者のメッセージを受信して画面に表示します。

各参加者が同じTopicを利用することで、複数人でのメッセージ交換を実現しています。

## テスト

パッケージのビルドとテストは、次のコマンドで実行できます。

```bash
$ colcon build --packages-select chat_pkg
$ colcon test --packages-select chat_pkg
$ colcon test-result --verbose
```

追加したテストでは、次の項目を確認します。

- 他の参加者からのメッセージ受信
- 参加通知メッセージの送信
- 自分が送信したメッセージの重複表示防止

## GitHub Actions

GitHub Actionsを利用して、ROS 2 Jazzy環境でのビルドとテストを自動実行します。

`main` ブランチへのPushやPull Requestをきっかけに、依存関係のインストール、パッケージのビルド、テストを実行します。

## ライセンス

このパッケージはApache License 2.0のもとで公開しています。

詳細は `LICENSE` ファイルを参照してください。

## 作者

Kou Moriyama

## 謝辞

ROS 2のPythonパッケージ作成時に生成されたテスト用ファイルを利用しています。元の著作権表示とライセンス表記を保持しています。