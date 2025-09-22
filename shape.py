import pygame
import sys
import math

def init(width=1366, height=768):
    """
    画面を初期化して Pygame のスクリーンを返します。

    引数:
        width (int): 画面の幅（ピクセル）
        height (int): 画面の高さ（ピクセル）

    Returns:
        pygame.Surface: 初期化されたスクリーンオブジェクト
    """
    try:
        pygame.init()
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("図形を一列に並べよう")
        return screen
    except Exception as e:
        raise RuntimeError(f"エラー: 画面の初期化に失敗しました。詳細: {e}")

def handle_events():
    """
    イベントを処理します。ウィンドウの×ボタンが押されたら終了します。
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

def draw_circle(screen, x, y, radius, color=(0, 128, 255)):
    """
    スクリーンに円を描画します。

    引数:
        screen (pygame.Surface): Pygameのスクリーンオブジェクト
        x (int): 円の中心のX座標
        y (int): 円の中心のY座標
        radius (int): 円の半径
        color (tuple): 円のRGBカラータプル（デフォルトは青）
    """
    try:
        if radius <= 0:
            raise ValueError("半径は正の数である必要があります。")
        pygame.draw.circle(screen, color, (int(x), int(y)), int(radius))
    except Exception as e:
        raise RuntimeError(f"エラー: 円の描画に失敗しました。詳細: {e}")

def draw_rectangle(screen, x, y, width, height, color=(255, 0, 0), border_width=0):
    """
    スクリーンに長方形を描画します。

    引数:
        screen (pygame.Surface): Pygameのスクリーンオブジェクト
        x (int): 長方形の左上隅のX座標
        y (int): 長方形の左上隅のY座標
        width (int): 長方形の幅
        height (int): 長方形の高さ
        color (tuple): 長方形のRGBカラータプル（デフォルトは赤）
        border_width (int): 境界線の太さ。0の場合は塗りつぶし
    """
    try:
        if width <= 0 or height <= 0:
            raise ValueError("長方形の幅と高さは正の数である必要があります。")
        pygame.draw.rect(screen, color, (int(x), int(y), int(width), int(height)), border_width)
    except Exception as e:
        raise RuntimeError(f"エラー: 長方形の描画に失敗しました。詳細: {e}")

def draw_line(screen, start_pos, end_pos, color=(0, 255, 0), width=1):
    """
    スクリーンに線を描画します。

    引数:
        screen (pygame.Surface): Pygameのスクリーンオブジェクト
        start_pos (tuple): 線の開始点 (x, y)
        end_pos (tuple): 線の終点 (x, y)
        color (tuple): 線のRGBカラータプル（デフォルトは緑）
        width (int): 線の太さ
    """
    try:
        pygame.draw.line(screen, color, (int(start_pos[0]), int(start_pos[1])),
                         (int(end_pos[0]), int(end_pos[1])), int(width))
    except Exception as e:
        raise RuntimeError(f"エラー: 線の描画に失敗しました。詳細: {e}")

def draw_polygon(screen, points, color=(255, 255, 0), border_width=0):
    """
    スクリーンに多角形を描画します。

    引数:
        screen (pygame.Surface): Pygameのスクリーンオブジェクト
        points (list): 多角形の頂点を表す (x, y) タプルのリスト
        color (tuple): 多角形のRGBカラータプル（デフォルトは黄色）
        border_width (int): 境界線の太さ。0の場合は塗りつぶし
    """
    try:
        if len(points) < 3:
            raise ValueError("多角形は3点以上の座標が必要です。")
        pygame.draw.polygon(screen, color, [(int(x), int(y)) for x, y in points], border_width)
    except Exception as e:
        raise RuntimeError(f"エラー: 多角形の描画に失敗しました。詳細: {e}")

def draw_sine_curve(screen, start_x, y_offset, amplitude, frequency, length, color=(255, 255, 255), thickness=1):
    """
    サインカーブを描画します。

    引数:
        screen (pygame.Surface): Pygameのスクリーンオブジェクト
        start_x (int): カーブの開始X座標
        y_offset (int): カーブの中心Y座標
        amplitude (float): 振幅（高さ）
        frequency (float): 周波数（波の密度）
        length (int): カーブの長さ（X軸方向の範囲）
        color (tuple): 線のRGBカラータプル（デフォルトは白）
        thickness (int): 線の太さ
    """
    try:
        if length <= 0:
            raise ValueError("サインカーブの長さは正の数である必要があります。")
        points = []
        for i in range(length):
            x = start_x + i
            y = y_offset + amplitude * math.sin(frequency * math.radians(i))
            points.append((x, int(y)))
        if len(points) > 1:
            pygame.draw.lines(screen, color, False, points, thickness)
    except Exception as e:
        raise RuntimeError(f"エラー: サインカーブの描画に失敗しました。詳細: {e}")

def draw_pie_slice(screen, center_x, center_y, radius, start_angle_deg, end_angle_deg, color, steps=50):
    """
    扇型を描画します。

    引数:
        screen (pygame.Surface): Pygameのスクリーンオブジェクト
        center_x (int): 扇型の中心のX座標
        center_y (int): 扇型の中心のY座標
        radius (int): 扇型の半径
        start_angle_deg (float): 開始角度（度数法）
        end_angle_deg (float): 終了角度（度数法）
        color (tuple): 扇型のRGBカラータプル
        steps (int): 円弧を形成する点の数（多いほど滑らか）
    """
    try:
        if radius <= 0:
            raise ValueError("扇型の半径は正の数である必要があります。")
        points = [(center_x, center_y)]
        start_angle_rad = math.radians(start_angle_deg)
        end_angle_rad = math.radians(end_angle_deg)
        if end_angle_rad < start_angle_rad:
            end_angle_rad += 2 * math.pi
        for i in range(steps + 1):
            angle = start_angle_rad + (end_angle_rad - start_angle_rad) * i / steps
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            points.append((int(x), int(y)))
        pygame.draw.polygon(screen, color, points)
    except Exception as e:
        raise RuntimeError(f"エラー: 扇型の描画に失敗しました。詳細: {e}")

def clear(screen):
    """
    スクリーン全体を黒で塗りつぶしてクリアします。

    引数:
        screen (pygame.Surface): Pygameのスクリーンオブジェクト
    """
    try:
        screen.fill((0, 0, 0))
    except Exception as e:
        raise RuntimeError(f"エラー: 画面のクリアに失敗しました。詳細: {e}")
