import sys # sysライブラリを読み込む
import pygame # pygameライブラリを読み込む
from pygame.locals import * # pygame.locals の定数を使う

# pygameを初期化する（ゲーム開始準備）
pygame.init()

# 画面設定(作成した画面情報を screen に保存)
# pygame.display = 画面表示機能 / set_mode = 画面設定 
# 800 → 横 / 600 → 縦
# screen は変数
screen = pygame.display.set_mode((800, 600))

# Trueの間はゲームが動く
# running は変数
running = True

# 点の座標(x → 横 / y → 縦)
x = 300
y = 200

# 移動速度
# 1回で5ピクセル移動する
# speed は変数
speed = 5

# ゴール座標(goal_x → 横 / goal_y → 縦)
goal_x = 700
goal_y = 500

# ゴールの横幅と縦幅
# goal_size は変数
goal_size = 30


# フォント作成
# None = デフォルトフォント
# 80 = 文字サイズ
font = pygame.font.Font(None, 80)

# クリア判定
# False = 未クリア
# True = クリア済み
clear = False

# 速度管理
clock = pygame.time.Clock()

# while は「繰り返し」
#running が True の間、処理を続ける
while running:

    # pygame.event.get() = 発生したイベント一覧を取得
    # for は繰り返し
    # event にイベントを1個ずつ入れる
    # 閉じる処理
    for event in pygame.event.get():

        # ×ボタン判定
        # QUIT は「閉じるボタン」
        # event.typeはイベントの種類
        if event.type == QUIT:
            # runningをFalseにしてループ終了
            running = False

    # キーボード状態取得
    # get_pressed()は「今押されているキー」を取得
    # key は変数
    key = pygame.key.get_pressed()

    # clearじゃない時だけ移動可能
    if clear == False:

        # ←キー
        # K_LEFT は定数
        if key[K_LEFT]:
            x -= speed

        # →キー
        if key[K_RIGHT]:
            x += speed

        # ↑キー
        if key[K_UP]:
            y -= speed

        # ↓キー
        if key[K_DOWN]:
            y += speed

    # 画面を黒でリセット
    # これがないとプレイヤー移動時に残像が残る
    screen.fill((0, 0, 0))

    # 点
    # draw.rect()は四角を描画する関数 rect は rectangle（四角）
    # 第1引数 screen → 描画先
    # 第2引数 (255,255,255) → 色（白）
    # 第3引数 (x, y, 10, 10) → 位置とサイズ
    chara = pygame.draw.rect(screen, (255, 255, 255), (x, y, 10, 10))

    # 緑色の四角を描画(ゴール)
    # 第1引数 screen → 描画先
    # 第2引数 (0, 255, 0) → 色（緑）
    # 第3引数 (goal_x, goal_y, goal_size, goal_size) → 位置とサイズ
    goal = pygame.draw.rect(screen,(0, 255, 0),(goal_x, goal_y, goal_size, goal_size))

    # 当たり判定
    # 当たったらクリア済みになる
    if chara.colliderect(goal):

        clear = True

    # クリア済みの場合
    if clear:
        # CLEAR文字表示
        text = font.render("CLEAR",True,(255, 255, 0))
        # 画面へ貼り付け
        screen.blit(text, (300, 250))



    # 描画内容を実際の画面に反映する
    # display.update() は「画面反映」(これがないと描画されない)
    pygame.display.update()

    # 1秒間に60回まで
    clock.tick(60)

# pygameを終了
pygame.quit()
# プログラムを完全終了
sys.exit()