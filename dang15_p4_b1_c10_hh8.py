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


def bt_dang15_p4_b1_c10_hh8(self):
    # Dạng 15: Tỉ số giữa diện tích xung quanh và diện tích toàn phần
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bo_so = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
        nua_a, d, b = random.choice(bo_so)
        a = 2 * nua_a
        p = (3 * a) // 2
        sxq = p * d
        # S_day = nua_a^2 * sqrt(3)
        s_day_he_so = nua_a**2
        s_day_val = Decimal(str(s_day_he_so)) * Decimal(str(math.sqrt(3)))
        s_tp_val = Decimal(str(sxq)) + s_day_val
        ti_so = (Decimal(str(sxq)) / s_tp_val).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        ti_so_str = str(ti_so).replace('.', ',')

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

        noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có độ dài cạnh đáy $a = %s\\text{ cm}$ và độ dài cạnh bên $b = %s\\text{ cm}$. Tính tỉ số giữa diện tích xung quanh và diện tích toàn phần của hình chóp đó (làm tròn kết quả đến chữ số thập phân thứ hai).\\\\
%s''' % (a, b, hinh_ve))

        loigiai = ('''Gọi $H$ là trung điểm của cạnh $AB$. Ta có $AH = \\frac{1}{2}AB = \\frac{1}{2} \\cdot %s = %s\\text{ (cm)}$.\\\\
Áp dụng định lí Pythagore vào tam giác $SAH$ vuông tại $H$, độ dài trung đoạn của hình chóp là:\\\\
$d = SH = \\sqrt{SA^2 - AH^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = %s\\text{ (cm)}$.\\\\
Nửa chu vi mặt đáy của hình chóp là $p = \\frac{3 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình chóp tam giác đều $S.ABC$ là:\\\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Áp dụng định lí Pythagore vào tam giác $AHC$ vuông tại $H$, chiều cao tam giác đáy $ABC$ là:\\\\
$CH = \\sqrt{AC^2 - AH^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = %s\\sqrt{3}\\text{ (cm)}$.\\\\
Diện tích mặt đáy $ABC$ là:\\\\
$S_{đáy} = \\frac{1}{2} \\cdot AB \\cdot CH = \\frac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\sqrt{3}\\text{ (cm}^2\\text{)}$.\\\\
Diện tích toàn phần của hình chóp là:\\\\
$S_{tp} = S_{xq} + S_{đáy} = %s + %s\\sqrt{3}\\text{ (cm}^2\\text{)}$.\\\\
Tỉ số giữa diện tích xung quanh và diện tích toàn phần của hình chóp là:\\\\
$\\frac{S_{xq}}{S_{tp}} = \\frac{%s}{%s + %s\\sqrt{3}} \\approx %s$.''' % (
            a, nua_a,
            b, nua_a, b**2, nua_a**2, d,
            a, p,
            p, d, sxq,
            a, nua_a, a**2, nua_a**2, nua_a,
            a, nua_a, s_day_he_so,
            sxq, s_day_he_so,
            sxq, sxq, s_day_he_so, ti_so_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
