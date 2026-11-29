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


def bt_dang1_p4_b1_c10_hh8(self):
    # Dạng 1: Tính diện tích xung quanh khi biết cạnh đáy và cạnh bên
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        # Bộ ba Pythagore (nua_day, d, b) với a = 2 * nua_day
        bo_so = [(6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20)]
        nua_a, d, b = random.choice(bo_so)
        a = 2 * nua_a
        p = Fraction(3 * a, 2)
        sxq = p * d

        p_str = str(int(p)) if p.denominator == 1 else '\\frac{%s}{%s}' % (p.numerator, p.denominator)
        sxq_str = str(int(sxq)) if sxq.denominator == 1 else '\\frac{%s}{%s}' % (sxq.numerator, sxq.denominator)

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

        noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có độ dài cạnh đáy $AB = %s\\text{ cm}$ và độ dài cạnh bên $SA = %s\\text{ cm}$. Tính độ dài trung đoạn và diện tích xung quanh của hình chóp đó.\\\\
%s''' % (a, b, hinh_ve))

        loigiai = ('''Gọi $H$ là trung điểm của cạnh đáy $AB$. Vì $\\Delta SAB$ cân tại $S$ nên đường trung tuyến $SH$ đồng thời là đường cao của mặt bên, do đó $SH$ là trung đoạn của hình chóp tam giác đều $S.ABC$.\\\\
Ta có: $AH = \\frac{1}{2}AB = \\frac{1}{2} \\cdot %s = %s\\text{ (cm)}$.\\\\
Áp dụng định lí Pythagore vào tam giác $SAH$ vuông tại $H$, ta có:\\\\
$SA^2 = SH^2 + AH^2$\\\\
$%s^2 = SH^2 + %s^2$\\\\
$SH^2 = %s - %s = %s$\\\\
$SH = %s\\text{ (cm)}$.\\\\
Vậy độ dài trung đoạn của hình chóp là $d = %s\\text{ cm}$.\\\\
Nửa chu vi mặt đáy của hình chóp tam giác đều $S.ABC$ là:\\\\
$p = \\frac{3 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình chóp tam giác đều $S.ABC$ là:\\\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Đại lượng} & \\textbf{Giá trị} \\\\
\\hline
Cạnh đáy $a$ & $%s\\text{ cm}$ \\\\
\\hline
Cạnh bên $b$ & $%s\\text{ cm}$ \\\\
\\hline
Trung đoạn $d$ & $%s\\text{ cm}$ \\\\
\\hline
Diện tích xung quanh $S_{xq}$ & $%s\\text{ cm}^2$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (
            a, nua_a,
            b, nua_a,
            b**2, nua_a**2, d**2,
            d, d,
            a, p_str,
            p_str, d, sxq_str,
            a, b, d, sxq_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
