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
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

from sympy.abc import x, y, z, t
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
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang19_p3_b2_c10_hh8(self):
    # Dạng 19 (Thực tế 4): Khối đá phong thủy hình chóp tam giác đều đều cạnh - tính khối lượng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([6, 9, 12])
        khoi_luong_rieng = random.choice([2.4, 2.5, 2.7, 2.8])
        klr_str = str(khoi_luong_rieng).replace('.', ',')
        # Thể tích tứ diện đều cạnh a: V = a^3 * sqrt(2) / 12
        v_val = (a ** 3) * math.sqrt(2) / 12.0
        m_val = v_val * khoi_luong_rieng
        number = Decimal(str(m_val))
        kq = number.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')

        s_day_he_so = (a ** 2) // 4
        r_he_so = a // 3
        h_trong_can = (a ** 2) - 3 * (r_he_so ** 2)

        noidungcauhoi = ('''Một khối đá phong thủy dạng hình chóp tam giác đều có tất cả các cạnh đều bằng $%s\\text{ cm}$. Biết loại đá này có khối lượng riêng là $%s\\text{ g/cm}^3$. Tính khối lượng của khối đá phong thủy đó (kết quả làm tròn đến hàng đơn vị, đơn vị: $\\text{gam}$).'''
                         % (a, klr_str))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''
\\begin{center}
\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (1.6,-1.5);
\\coordinate (C) at (4.2,0);
\\coordinate (I) at ($(B)!0.5!(C)$);
\\coordinate (H) at ($(A)!0.6667!(I)$);
\\coordinate (S) at ($(H)+(0,3.2)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(I);
\\draw[line width=1pt, dashed] (A)--(C) (A)--(I) (S)--(H);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (I) circle (1pt) node[below right] {$I$};
\\fill (H) circle (1pt) node[below left] {$H$};
\\fill (S) circle (1pt) node[above] {$S$};
\\end{tikzpicture}
\\end{center}

Mặt đáy $ABC$ là tam giác đều cạnh $%s\\text{ cm}$ có chiều cao $AI = \\dfrac{%s\\sqrt{3}}{2}\\text{ cm}$ và diện tích:\\
$S = \\dfrac{1}{2} \\cdot %s \\cdot \\dfrac{%s\\sqrt{3}}{2} = %s\\sqrt{3}\\text{ (cm}^2\\text{)}$.\\
Gọi $H$ là trọng tâm tam giác $ABC$, ta có $AH = \\dfrac{2}{3} AI = %s\\sqrt{3}\\text{ (cm)}$.\\
Chiều cao của khối đá là: $SH = \\sqrt{SA^2 - AH^2} = \\sqrt{%s^2 - (%s\\sqrt{3})^2} = \\sqrt{%s}\\text{ (cm)}$.\\
Thể tích của khối đá là: $V = \\dfrac{1}{3} S \\cdot SH = \\dfrac{1}{3} \\cdot %s\\sqrt{3} \\cdot \\sqrt{%s} \\approx %s\\text{ (cm}^3\\text{)}$.\\
Khối lượng của khối đá phong thủy là: $m = V \\cdot %s \\approx %s\\text{ (gam)}$.'''
                   % (a, a, a, a, s_day_he_so, r_he_so, a, r_he_so, h_trong_can, s_day_he_so, h_trong_can,
                      str(Decimal(str(v_val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ','),
                      klr_str, kq_str))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
