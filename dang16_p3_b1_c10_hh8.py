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


def bt_dang16_p3_b1_c10_hh8(self):
    # Dạng 16: Bài toán thực tế tính diện tích decal dán kín khối rubik dạng hình chóp tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([6, 8, 10, 12, 14, 16, 18, 20])
        h_mat_val = a * math.sqrt(3) / 2
        h_mat_dec = Decimal(str(h_mat_val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        h_mat_str = str(h_mat_dec).replace('.', ',')
        s_4mat = Decimal('2') * Decimal(str(a)) * h_mat_dec
        kq = s_4mat.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq)

        noidungcauhoi = (
            'Một khối rubik biến thể (Pyraminx) có dạng hình chóp tam giác đều với tất cả các cạnh đều bằng $%s\\text{ cm}$ '
            'và độ dài đường cao mỗi mặt tam giác bằng $%s\\text{ cm}$ (mô phỏng như hình vẽ). '
            'Người ta muốn dán decal màu kín cả $4$ mặt của khối rubik đó. '
            'Tổng diện tích decal cần dùng bằng bao nhiêu xăng-ti-mét vuông? (Làm tròn kết quả đến hàng đơn vị).\n'
            '\\begin{center}\n'
            '       \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '        \\coordinate (A) at (0,0);\n'
            '        \\coordinate (B) at (2.2,-1.4);\n'
            '        \\coordinate (C) at (5.2,0);\n'
            '        \\coordinate (H) at ($(A)!0.5!(B)$);\n'
            '        \\coordinate (M) at ($(B)!0.5!(C)$);\n'
            '        \\coordinate (O) at (intersection of C--H and A--M);\n'
            '        \\coordinate (S) at ($(O)+(0,3.8)$);\n'
            '        \\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(H);\n'
            '        \\draw[line width=1pt, dashed] (A)--(C) (C)--(H) (S)--(O) (O)--(H);\n'
            '        \\fill (A) circle (1pt) node[left] {$A$};\n'
            '        \\fill (B) circle (1pt) node[below] {$B$};\n'
            '        \\fill (C) circle (1pt) node[right] {$C$};\n'
            '        \\fill (S) circle (1pt) node[above] {$S$};\n'
            '        \\fill (H) circle (1pt) node[below left] {$H$};\n'
            '        \\fill (O) circle (1pt) node[below right] {$O$};\n'
            '       \\end{tikzpicture}\n'
            '        \\end{center}'
            % (a, h_mat_str)
        )

        s_1mat_str = str((Decimal('0.5') * Decimal(str(a)) * h_mat_dec).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
        s_4mat_str = str(s_4mat).replace('.', ',')

        loigiai = (
            'Vì khối rubik có dạng hình chóp tam giác đều có tất cả các cạnh bằng nhau nên cả $4$ mặt của khối rubik đều là các tam giác đều bằng nhau có cạnh bằng $%s\\text{ cm}$ và đường cao bằng $%s\\text{ cm}$.\\\\'
            'Diện tích của một mặt khối rubik là:\\\\'
            '$S_1 = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Tổng diện tích decal cần dùng để dán kín cả $4$ mặt của khối rubik là:\\\\'
            '$S_{tp} = 4 \\cdot %s = %s \\approx %s\\text{ (cm}^2\\text{)}$.'
            % (a, h_mat_str, a, h_mat_str, s_1mat_str, s_1mat_str, s_4mat_str, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
