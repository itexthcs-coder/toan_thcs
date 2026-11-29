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


def bt_dang19_p4_b1_c10_hh8(self):
    # Dạng 19: Ứng dụng thực tế - Đong đếm chất lỏng bằng phễu chóp tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a = random.choice([6, 8, 10, 12])
        h = random.choice([9, 12, 15, 18])
        dung_tich_lit = random.choice([1, 2])
        dung_tich_cm3 = dung_tich_lit * 1000
        nua_a = a // 2
        he_so_s = nua_a**2
        s_day = (Decimal(str(he_so_s)) * Decimal('1.73')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        v_pheu = (s_day * Decimal(str(h)) / Decimal('3')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        so_lan_chia = (Decimal(str(dung_tich_cm3)) / v_pheu).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        so_lan_nguyen = math.ceil(float(Decimal(str(dung_tich_cm3)) / v_pheu))

        s_day_str = str(s_day).replace('.', ',')
        v_pheu_str = str(v_pheu).replace('.', ',')
        so_lan_chia_str = str(so_lan_chia).replace('.', ',')

        hinh_ve = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2,-1.5);
\\coordinate (C) at (5,0);
\\coordinate (H) at ($(A)!0.5!(B)$);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (O) at (intersection of C--H and A--M);
\\coordinate (S) at ($(O)+(0,3.8)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(H);
\\draw[line width=1pt, dashed] (A)--(C) (C)--(H) (A)--(M) (S)--(O) (O)--(H);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (H) circle (1pt) node[below left] {$H$};
\\fill (O) circle (1pt) node[below] {$O$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Một chiếc phễu đong chất lỏng có dạng hình chóp tam giác đều với cạnh đáy ở miệng phễu dài $%s\\text{ cm}$ và chiều cao của phễu là $%s\\text{ cm}$. Người ta dùng chiếc phễu này để múc đầy nước và đổ vào một bình chứa có dung tích $%s\\text{ lít}$ ($%s\\text{ cm}^3$). Hỏi cần phải đổ ít nhất bao nhiêu lần phễu đầy nước thì mới làm đầy được bình chứa đó? (Lấy $\\sqrt{3} \\approx 1,73$ và làm tròn các kết quả trung gian đến chữ số thập phân thứ hai).\\\\
%s''' % (a, h, dung_tich_lit, dung_tich_cm3, hinh_ve))

        loigiai = ('''Chiều cao của tam giác đều ở miệng phễu (cạnh $a = %s\\text{ cm}$) là:\\\\
$h_{đáy} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = %s\\sqrt{3}\\text{ (cm)}$.\\\\
Diện tích miệng phễu là:\\\\
$S = \\frac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\sqrt{3} \\approx %s \\cdot 1,73 = %s\\text{ (cm}^2\\text{)}$.\\\\
Dung tích (thể tích) của chiếc phễu là:\\\\
$V = \\frac{1}{3}S \\cdot h \\approx \\frac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Tỉ số giữa dung tích bình chứa và dung tích chiếc phễu là:\\\\
$\\frac{%s}{%s} \\approx %s$.\\\\
Vì số lần múc nước phải là số tự nhiên nên để làm đầy bình chứa $%s\\text{ lít}$, cần phải đổ ít nhất $%s$ lần phễu đầy nước.''' % (
            a,
            a, nua_a, a**2, nua_a**2, nua_a,
            a, nua_a, he_so_s, he_so_s, s_day_str,
            s_day_str, h, v_pheu_str,
            dung_tich_cm3, v_pheu_str, so_lan_chia_str,
            dung_tich_lit, so_lan_nguyen
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
