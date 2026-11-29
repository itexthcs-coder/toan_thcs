import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang6_p2_b2_c10_hh8(self):
    def fmt_num(val):
        if isinstance(val, int):
            return str(val)
        if isinstance(val, float):
            if val.is_integer():
                return str(int(val))
            s = f"{val:.6f}".rstrip('0').rstrip('.')
            return s.replace('.', ',')
        if isinstance(val, Decimal):
            s = str(val.normalize())
            if 'E' in s or 'e' in s:
                s = f"{val:.6f}".rstrip('0').rstrip('.')
            return s.replace('.', ',')
        return str(val).replace('.', ',')

    def round_dec(val, digits=2):
        d = Decimal(str(val))
        fmt = '1' if digits == 0 else '0.' + '0' * digits
        return d.quantize(Decimal(fmt), rounding=ROUND_HALF_UP)

    def simp_sqrt(n):
        # Returns LaTeX string for sqrt(n) simplified: a\sqrt{b} or integer
        if n == 0:
            return "0"
        root = math.isqrt(n)
        if root * root == n:
            return str(root)
        outside = 1
        inside = n
        i = 2
        while i * i <= inside:
            while inside % (i * i) == 0:
                outside *= i
                inside //= (i * i)
            i += 1
        if outside == 1:
            return "\\sqrt{%s}" % inside
        return "%s\\sqrt{%s}" % (outside, inside)

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    # TikZ hình chóp tứ giác đều chuẩn (màu black, nét 1pt, điểm 1pt, font footnotesize)
    tikz_chop_tu_giac_deu = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (-1.5,-1.3);\n"
        "\\coordinate (C) at (2.8,-1.3);\n"
        "\\coordinate (D) at (4.3,0);\n"
        "\\coordinate (O) at (1.4,-0.65);\n"
        "\\coordinate (S) at (1.4,3.3);\n"
        "\\coordinate (H) at (3.55,-0.65);\n"
        "\\draw[line width=1pt] (S)--(B) (S)--(C) (S)--(D) (B)--(C)--(D) (S)--(H);\n"
        "\\draw[line width=1pt, dashed] (S)--(A) (A)--(B) (A)--(D) (A)--(C) (B)--(D) (S)--(O) (O)--(H);\n"
        "\\draw[line width=1pt] (1.4,-0.4) -- (1.65,-0.4) -- (1.65,-0.65);\n"
        "\\draw[line width=1pt] (3.42,-0.5) -- (3.62,-0.5) -- (3.73,-0.65);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\fill (O) circle (1pt) node[below] {$O$};\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\fill (H) circle (1pt) node[below right] {$H$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ hình chóp tam giác đều chuẩn
    tikz_chop_tam_giac_deu = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (4.5,0);\n"
        "\\coordinate (A) at (1.6,-1.4);\n"
        "\\coordinate (I) at (3.05,-0.7);\n"
        "\\coordinate (H) at (2.03,-0.47);\n"
        "\\coordinate (S) at (2.03,3.2);\n"
        "\\draw[line width=1pt] (S)--(B) (S)--(A) (S)--(C) (B)--(A)--(C) (S)--(I);\n"
        "\\draw[line width=1pt, dashed] (B)--(C) (S)--(H) (B)--(I);\n"
        "\\fill (A) circle (1pt) node[below] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[right] {$C$};\n"
        "\\fill (H) circle (1pt) node[below left] {$H$};\n"
        "\\fill (I) circle (1pt) node[below right] {$I$};\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ khối ghép lập phương/hộp chữ nhật + chóp tứ giác đều
    tikz_khoi_ghep = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A1) at (0,0);\n"
        "\\coordinate (B1) at (-1.3,-1.1);\n"
        "\\coordinate (C1) at (2.5,-1.1);\n"
        "\\coordinate (D1) at (3.8,0);\n"
        "\\coordinate (A) at (0,2.2);\n"
        "\\coordinate (B) at (-1.3,1.1);\n"
        "\\coordinate (C) at (2.5,1.1);\n"
        "\\coordinate (D) at (3.8,2.2);\n"
        "\\coordinate (O) at (1.25,1.65);\n"
        "\\coordinate (S) at (1.25,4.8);\n"
        "\\draw[line width=1pt] (B1)--(C1)--(D1) (B1)--(B) (C1)--(C) (D1)--(D) (B)--(C)--(D) (S)--(B) (S)--(C) (S)--(D);\n"
        "\\draw[line width=1pt, dashed] (A1)--(B1) (A1)--(D1) (A1)--(A) (A)--(B) (A)--(D) (S)--(A) (A)--(C) (B)--(D) (S)--(O);\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\fill (O) circle (1pt) node[below] {$O$};\n"
        "\\fill (A) circle (1pt) node[left] {$A$};\n"
        "\\fill (B) circle (1pt) node[left] {$B$};\n"
        "\\fill (C) circle (1pt) node[right] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ cắt khối lập phương thành hình chóp tứ giác đều
    tikz_cat_lap_phuong = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (-1.4,-1.2);\n"
        "\\coordinate (C) at (2.8,-1.2);\n"
        "\\coordinate (D) at (4.2,0);\n"
        "\\coordinate (A1) at (0,3.2);\n"
        "\\coordinate (B1) at (-1.4,2.0);\n"
        "\\coordinate (C1) at (2.8,2.0);\n"
        "\\coordinate (D1) at (4.2,3.2);\n"
        "\\coordinate (S) at (1.4,2.6);\n"
        "\\draw[line width=1pt] (B)--(C)--(D) (B)--(B1) (C)--(C1) (D)--(D1) (A1)--(B1)--(C1)--(D1)--cycle (A1)--(C1) (B1)--(D1);\n"
        "\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1) (S)--(A) (S)--(B) (S)--(C) (S)--(D);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[right] {$D$};\n"
        "\\fill (A1) circle (1pt) node[above left] {$A'$};\n"
        "\\fill (B1) circle (1pt) node[left] {$B'$};\n"
        "\\fill (C1) circle (1pt) node[right] {$C'$};\n"
        "\\fill (D1) circle (1pt) node[above right] {$D'$};\n"
        "\\fill (S) circle (1pt) node[above] {$S$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # TikZ hình khai triển từ tấm bìa vuông
    tikz_khai_trien = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (P1) at (-2,-2);\n"
        "\\coordinate (P2) at (2,-2);\n"
        "\\coordinate (P3) at (2,2);\n"
        "\\coordinate (P4) at (-2,2);\n"
        "\\coordinate (Q1) at (-0.7,-0.7);\n"
        "\\coordinate (Q2) at (0.7,-0.7);\n"
        "\\coordinate (Q3) at (0.7,0.7);\n"
        "\\coordinate (Q4) at (-0.7,0.7);\n"
        "\\coordinate (T1) at (0,-2);\n"
        "\\coordinate (T2) at (2,0);\n"
        "\\coordinate (T3) at (0,2);\n"
        "\\coordinate (T4) at (-2,0);\n"
        "\\draw[line width=1pt, dashed] (P1)--(P2)--(P3)--(P4)--cycle;\n"
        "\\draw[line width=1pt] (Q1)--(Q2)--(Q3)--(Q4)--cycle;\n"
        "\\draw[line width=1pt] (Q1)--(T1)--(Q2) (Q2)--(T2)--(Q3) (Q3)--(T3)--(Q4) (Q4)--(T4)--(Q1);\n"
        "\\fill (Q1) circle (1pt); \\fill (Q2) circle (1pt); \\fill (Q3) circle (1pt); \\fill (Q4) circle (1pt);\n"
        "\\fill (T1) circle (1pt); \\fill (T2) circle (1pt); \\fill (T3) circle (1pt); \\fill (T4) circle (1pt);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    # Dạng 6: Biết cạnh đáy và chiều cao, dùng Pythagore tìm trung đoạn và Sxq
    triples = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20)]
    half_a, h, d = random.choice(triples)
    a = 2 * half_a
    p = 2 * a
    Sxq = p * d

    nb_da_1_d = '\\True Độ dài đoạn thẳng $OH$ bằng $%s$ cm' % half_a
    nb_da_1_s = 'Độ dài đoạn thẳng $OH$ bằng $%s$ cm' % a
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Vì $O$ là tâm của hình vuông $ABCD$ và $H$ là trung điểm của cạnh $CD$ nên $OH$ là đường trung bình của tam giác $ACD$ '
        '(hoặc bằng một nửa cạnh hình vuông $ABCD$).\\\\ '
        'Do đó $OH = \\dfrac{AB}{2} = \\dfrac{%s}{2} = %s$ (cm).'
        % (a, half_a)
    )

    th_da_1_d = '\\True Tam giác $SOH$ vuông tại $O$'
    th_da_1_s = 'Tam giác $SOH$ vuông tại $H$'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Vì $SO$ là đường cao của hình chóp tứ giác đều $S.ABCD$ nên $SO \\perp (ABCD)$. '
        'Suy ra $SO \\perp OH$, tức là tam giác $SOH$ vuông tại $O$.'
    )

    vd_da_1_d = '\\True Độ dài trung đoạn $SH$ bằng $%s$ cm' % d
    vd_da_1_s = 'Độ dài trung đoạn $SH$ bằng $%s$ cm' % (h + 1)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Áp dụng định lí Pythagore cho tam giác $SOH$ vuông tại $O$, ta có:\\\\ '
        '$SH^2 = SO^2 + OH^2 = %s^2 + %s^2 = %s + %s = %s$.\\\\ '
        'Suy ra độ dài trung đoạn $SH = \\sqrt{%s} = %s$ (cm).'
        % (h, half_a, h*h, half_a*half_a, d*d, d*d, d)
    )

    vdc_da_1_d = '\\True Diện tích xung quanh của hình chóp $S.ABCD$ bằng $%s$ $\\text{cm}^2$' % Sxq
    vdc_da_1_s = 'Diện tích xung quanh của hình chóp $S.ABCD$ bằng $%s$ $\\text{cm}^2$' % (2 * Sxq)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Nửa chu vi đáy của hình chóp là: $p = \\dfrac{4 \\cdot %s}{2} = %s$ (cm).\\\\ '
        'Diện tích xung quanh của hình chóp $S.ABCD$ là: $S_{xq} = p \\cdot d = %s \\cdot %s = %s$ ($\\text{cm}^2$).'
        % (a, p, p, d, Sxq)
    )

    noidungcauhoi = (
        'Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $AB = %s$ cm, chiều cao $SO = %s$ cm. '
        'Gọi $H$ là trung điểm của cạnh $CD$.\n'
        '%s\n'
        'Xét tính đúng, sai của các khẳng định sau:'
        % (a, h, tikz_chop_tu_giac_deu)
    )

    # Lặp đến khi đáp án có từ 1 đến 3 mệnh đề đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    # Gán lại vào list và xáo trộn từng ý
    list_nb_1 = [nb_da_1]
    list_nb_2 = [loigiai_nb_1]

    list_th_1 = [th_da_1]
    list_th_2 = [loigiai_th_1]

    list_vd_1 = [vd_da_1]
    list_vd_2 = [loigiai_vd_1]

    list_vdc_1 = [vdc_da_1]
    list_vdc_2 = [loigiai_vdc_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn đúng chuẩn @tf
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers_nb[0]) + '}\n'
        '{' + str(shuffled_answers_th[0]) + '}\n'
        '{' + str(shuffled_answers_vd[0]) + '}\n'
        '{' + str(shuffled_answers_vdc[0]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
        '\\item ' + str(shuffled_solutions_th[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
