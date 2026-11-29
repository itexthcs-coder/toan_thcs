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


def bt_dang2_p4_b1_c10_hh8(self):
    # Dạng 2: Tính diện tích toàn phần của hình chóp tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a = random.choice([4, 6, 8, 10, 12, 14])
        d = random.randint(a + 2, a + 10)
        nua_a = a // 2
        h_day_sq = a**2 - nua_a**2
        h_day_val = Decimal(str(math.sqrt(h_day_sq))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        h_day_str = str(h_day_val).replace('.', ',')

        p = (3 * a) // 2
        sxq = p * d
        s_day = (Decimal(str(a)) * h_day_val / Decimal('2')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        s_day_str = str(s_day).replace('.', ',')
        s_tp = Decimal(str(sxq)) + s_day
        s_tp_str = str(s_tp).replace('.', ',')

        hinh_ve = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (0,0);
\\coordinate (N) at (2,-1.5);
\\coordinate (P) at (5,0);
\\coordinate (I) at ($(N)!0.5!(P)$);
\\coordinate (K) at ($(M)!0.5!(N)$);
\\coordinate (O) at (intersection of M--I and P--K);
\\coordinate (S) at ($(O)+(0,3.8)$);
\\draw[line width=1pt] (S)--(M) (S)--(N) (S)--(P) (M)--(N)--(P) (S)--(I);
\\draw[line width=1pt, dashed] (M)--(P) (M)--(I) (P)--(K) (S)--(O);
\\fill (M) circle (1pt) node[left] {$M$};
\\fill (N) circle (1pt) node[below] {$N$};
\\fill (P) circle (1pt) node[right] {$P$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (I) circle (1pt) node[below right] {$I$};
\\fill (O) circle (1pt) node[below] {$O$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Một hình chóp tam giác đều $S.MNP$ có cạnh đáy bằng $%s\\text{ cm}$ và trung đoạn bằng $%s\\text{ cm}$. Hãy tính diện tích toàn phần của hình chóp (làm tròn các kết quả trung gian và kết quả cuối cùng đến chữ số thập phân thứ hai, lấy $\\sqrt{%s} \\approx %s$).\\\\
%s''' % (a, d, h_day_sq, h_day_str, hinh_ve))

        loigiai = ('''Nửa chu vi mặt đáy của hình chóp tam giác đều $S.MNP$ là:\\\\
$p = \\frac{3 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình chóp tam giác đều $S.MNP$ là:\\\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Gọi $I$ là trung điểm của cạnh $NP$. Vì $\\Delta MNP$ đều nên đường trung tuyến $MI$ đồng thời là đường cao của tam giác đáy.\\\\
Ta có: $IN = \\frac{1}{2}NP = \\frac{1}{2} \\cdot %s = %s\\text{ (cm)}$.\\\\
Áp dụng định lí Pythagore vào tam giác $MIN$ vuông tại $I$, ta có:\\\\
$MI^2 + IN^2 = MN^2$\\\\
$MI^2 + %s^2 = %s^2$\\\\
$MI^2 = %s - %s = %s$\\\\
$MI = \\sqrt{%s} \\approx %s\\text{ (cm)}$.\\\\
Diện tích mặt đáy $MNP$ là:\\\\
$S_{đáy} = \\frac{1}{2} \\cdot NP \\cdot MI \\approx \\frac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của hình chóp tam giác đều $S.MNP$ là:\\\\
$S_{tp} = S_{xq} + S_{đáy} \\approx %s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Thành phần diện tích} & \\textbf{Kết quả} \\\\
\\hline
Diện tích xung quanh $S_{xq}$ & $%s\\text{ cm}^2$ \\\\
\\hline
Diện tích mặt đáy $S_{đáy}$ & $\\approx %s\\text{ cm}^2$ \\\\
\\hline
Diện tích toàn phần $S_{tp}$ & $\\approx %s\\text{ cm}^2$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (
            a, p,
            p, d, sxq,
            a, nua_a,
            nua_a, a,
            a**2, nua_a**2, h_day_sq,
            h_day_sq, h_day_str,
            a, h_day_str, s_day_str,
            sxq, s_day_str, s_tp_str,
            sxq, s_day_str, s_tp_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
