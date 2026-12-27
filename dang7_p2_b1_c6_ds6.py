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

def bt_dang7_p2_b1_c6_ds6(self):
    # Dạng 7: Trò chơi dò đường đi qua các ô chứa phân số bằng nhau trên bảng lưới (TikZ)
    base_list = [(-3, 4), (-2, 3), (-3, 5), (-2, 5)]
    p, q = random.choice(base_list)
    k_choices = [2, 3, 4, 5, 7, 9, -6, -8, -11]
    random.shuffle(k_choices)
    # 5 o duong di dung tu Bat dau (0,0) -> A(2.5,0) -> B(5,0) -> C(5,2) -> D(2.5,2) -> Kho bau (5,4) khong:
    # Ve luoi 3x3 o (9 nut):
    # (0,0)=Bat dau, (2.4,0)=N1, (4.8,0)=N2, (0,1.8)=N3, (2.4,1.8)=N4, (4.8,1.8)=N5, (0,3.6)=N6, (2.4,3.6)=N7, (4.8,3.6)=Kho bau
    # Duong dung duy nhat: Bat dau -> N1 -> N4 -> N7 -> Kho bau (hoac Bat dau -> N1 -> N2 -> N5 -> Kho bau)
    # Chon: Bat dau -> N1 -> N4 -> N7 -> Kho bau (qua 3 o dung, 1 o trung gian N2 cung dung hoac N5 sai!)
    k1, k2, k3 = k_choices[0], k_choices[1], k_choices[2]
    n1 = (p * k1, q * k1)
    n4 = (p * k2, q * k2)
    n7 = (p * k3, q * k3)
    # Cac o sai khong bang p/q:
    n2 = (-p * 2, q * 2 + 1)
    n3 = (p * 3 + 1, q * 3)
    n5 = (q * 2, p * 2)
    n6 = (-p * 4, q * 4)

    def ps_box(pair):
        return '\\dfrac{%s}{%s}' % (pair[0], pair[1])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1pt] (0,0)--(4.8,0) (0,1.8)--(4.8,1.8) (0,3.6)--(4.8,3.6);\n'
        '\\draw[line width=1pt] (0,0)--(0,3.6) (2.4,0)--(2.4,3.6) (4.8,0)--(4.8,3.6);\n'
        '\\node[draw, rounded corners, fill=black!15, inner sep=4pt] at (0,0) {Bắt đầu};\n'
        '\\node[draw, fill=white, inner sep=3pt] at (2.4,0) {$%s$};\n'
        '\\node[draw, fill=white, inner sep=3pt] at (4.8,0) {$%s$};\n'
        '\\node[draw, fill=white, inner sep=3pt] at (0,1.8) {$%s$};\n'
        '\\node[draw, fill=white, inner sep=3pt] at (2.4,1.8) {$%s$};\n'
        '\\node[draw, fill=white, inner sep=3pt] at (4.8,1.8) {$%s$};\n'
        '\\node[draw, fill=white, inner sep=3pt] at (0,3.6) {$%s$};\n'
        '\\node[draw, fill=white, inner sep=3pt] at (2.4,3.6) {$%s$};\n'
        '\\node[draw, rounded corners, fill=black!22, inner sep=4pt] at (4.8,3.6) {Đích};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (ps_box(n1), ps_box(n2), ps_box(n3), ps_box(n4), ps_box(n5), ps_box(n6), ps_box(n7))
    )

    noidungcauhoi = ('Trong trò chơi dò đường từ ô \\textbf{Bắt đầu} đến ô \\textbf{Đích}, bạn Việt chỉ được đi theo các đoạn thẳng nối các ô sao cho mọi ô đi qua đều chứa phân số bằng phân số $\\dfrac{%s}{%s}$ (như sơ đồ bên dưới). Xét tính đúng, sai của các khẳng định sau:\n%s' % (p, q, tikz))

    l1 = [
        ('\\True Từ ô Bắt đầu, Việt chỉ có duy nhất $1$ lựa chọn đi sang phải đến ô $%s$' % (ps_box(n1)),
         'Đúng. Từ Bắt đầu chỉ có hai hướng đi tới ô $%s$ (bằng $\\dfrac{%s}{%s}$) và ô $%s$ (khác $\\dfrac{%s}{%s}$), nên Việt chỉ có duy nhất $1$ đường đi sang phải tới ô $%s$.' % (ps_box(n1), p, q, ps_box(n3), p, q, ps_box(n1))),
        ('Từ ô Bắt đầu, Việt có thể đi lên phía trên qua ô $%s$ vì phân số này bằng $\\dfrac{%s}{%s}$' % (ps_box(n3), p, q),
         'Sai. Kiểm tra tích chéo: $(%s)\\cdot %s \\neq %s \\cdot (%s)$, nên ô $%s$ không bằng $\\dfrac{%s}{%s}$.' % (p, n3[1], q, n3[0], ps_box(n3), p, q))
    ]
    l2 = [
        ('\\True Ô chứa phân số $%s$ nằm trong đường đi đúng vì $(%s) \\cdot (%s) = %s \\cdot (%s)$' % (ps_box(n4), p, n4[1], q, n4[0]),
         'Đúng. Tích chéo $(%s) \\cdot (%s) = %s$ và $%s \\cdot (%s) = %s$ bằng nhau nên $%s = \\dfrac{%s}{%s}$.' % (p, n4[1], p * n4[1], q, n4[0], q * n4[0], ps_box(n4), p, q)),
        ('Từ ô $%s$, Việt có thể rẽ phải tới ô $%s$ vì có cùng phân số bằng $\\dfrac{%s}{%s}$' % (ps_box(n1), ps_box(n2), p, q),
         'Sai. Phân số $%s$ có dấu trái với $\\dfrac{%s}{%s}$ (và mẫu số không tỉ lệ) nên không bằng $\\dfrac{%s}{%s}$.' % (ps_box(n2), p, q, p, q))
    ]
    l3 = [
        ('\\True Đường đi đúng duy nhất tới Đích gồm lần lượt các ô: Bắt đầu $\\to %s \\to %s \\to %s \\to$ Đích' % (ps_box(n1), ps_box(n4), ps_box(n7)),
         'Đúng. Rút gọn các phân số ta thấy đúng $3$ ô ở cột giữa là $%s$, $%s$, $%s$ đều bằng $\\dfrac{%s}{%s}$, tạo đường đi duy nhất từ Bắt đầu $\\to %s \\to %s \\to %s \\to$ Đích.' % (ps_box(n1), ps_box(n4), ps_box(n7), p, q, ps_box(n1), ps_box(n4), ps_box(n7))),
        ('Trên sơ đồ có ít nhất $2$ đường đi hợp lệ khác nhau từ Bắt đầu đến Đích',
         'Sai. Trong $7$ ô phân số chỉ có đúng $3$ ô bằng $\\dfrac{%s}{%s}$ nằm thẳng ở cột giữa nên chỉ có duy nhất $1$ đường đi tới Đích.' % (p, q))
    ]
    l4 = [
        ('\\True Phân số $%s$ ở góc trên bên trái không bằng $\\dfrac{%s}{%s}$ vì hai phân số này trái dấu nhau' % (ps_box(n6), p, q),
         'Đúng. Vì $\\dfrac{%s}{%s} < 0$ còn $%s > 0$ nên hai phân số không thể bằng nhau.' % (p, q, ps_box(n6))),
        ('Ô chứa phân số $%s$ bằng $\\dfrac{%s}{%s}$ khi rút gọn cho $2$' % (ps_box(n5), p, q),
         'Sai. Rút gọn $%s$ cho $2$ ta được $\\dfrac{%s}{%s}$, đây là phân số nghịch đảo, không bằng $\\dfrac{%s}{%s}$.' % (ps_box(n5), q, p, p, q))
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
