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
from mpl_toolkits.mplot3d import Axes3D


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_short_ans(noidungcauhoi, kq_str, loigiai):
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang10_p3_b3_c4_hh6(self):
    # Chọn các cặp (oa, bf) cho số đo nguyên hoặc thập phân trong [1, 9.99] tối đa 4 ký tự
    # Nếu tính chu vi hình lục giác đều khi biết S_luc và BF -> OA nguyên!
    # Hoặc cho oa = 20, bf = 34.6 -> S_luc = 1038 (nguyên <= 9999)
    # Hoặc cho oa = 2, bf = 3.46 -> S_thoi = 3.46 (4 ký tự, <= 9.99)
    dang = random.choice(['luc_nguyen', 'thoi_tp'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (180:1.4); \\coordinate (B) at (120:1.4);\n'
        '\\coordinate (C) at (60:1.4); \\coordinate (D) at (0:1.4);\n'
        '\\coordinate (E) at (-60:1.4); \\coordinate (F) at (-120:1.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F) (B)--(F);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    if dang == 'luc_nguyen':
        data = [(20, 346), (40, 693), (60, 1039), (10, 173)]
        oa, bf10 = random.choice(data)
        if oa == 10:
            # S_thoi = 5 * 17.3 = 86.5 (không nguyên), đổi sang (20, 346) hoặc nhân 2 -> chỉ giữ bộ chia hết
            oa, bf10 = (20, 346)
        bf_frac = Fraction(bf10, 10)
        bf_str = fmt_dec(bf_frac)
        s_thoi = int(Fraction(oa) * bf_frac / 2)
        s_luc = 3 * s_thoi
        cv = 6 * oa
        noidungcauhoi = (
            'Cho hình lục giác đều $ABCDEF$ tâm $O$ (như hình vẽ), biết chu vi của hình lục giác đều bằng $%s\\text{ cm}$ và độ dài đoạn $BF = %s\\text{ cm}$. '
            'Diện tích hình lục giác đều $ABCDEF$ bằng bao nhiêu $\\text{cm}^2$?\n%s' % (cv, bf_str, tikz)
        )
        kq_str = str(s_luc)
        loigiai = (
            'Độ dài cạnh hình lục giác đều (cũng bằng độ dài đoạn $OA$) là: $%s : 6 = %s\\text{ (cm)}$.\\\\ '
            'Diện tích hình thoi $ABOF$ là: $S_{ABOF} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\ '
            'Vì lục giác đều gồm $6$ tam giác đều (tức bằng $3$ lần hình thoi $ABOF$) nên diện tích hình lục giác đều $ABCDEF$ là:\\\\ '
            '$S_{ABCDEF} = 3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.'
            % (cv, oa, oa, bf_str, s_thoi, s_thoi, s_luc)
        )
    else:
        data_tp = [(2, 346), (2, 35), (3, 52)]
        oa, bf_num = random.choice(data_tp)
        den = 100 if bf_num > 100 else 10
        bf_frac = Fraction(bf_num, den)
        bf_str = fmt_dec(bf_frac)
        s_thoi = Fraction(oa) * bf_frac / 2
        kq_str = fmt_dec(s_thoi)
        cv = 6 * oa
        noidungcauhoi = (
            'Cho hình lục giác đều $ABCDEF$ tâm $O$ (như hình vẽ), biết chu vi của hình lục giác đều bằng $%s\\text{ cm}$ và độ dài đoạn $BF = %s\\text{ cm}$. '
            'Diện tích hình thoi $ABOF$ bằng bao nhiêu $\\text{cm}^2$?\n%s' % (cv, bf_str, tikz)
        )
        loigiai = (
            'Độ dài cạnh hình lục giác đều (bằng $OA$) là: $%s : 6 = %s\\text{ (cm)}$.\\\\ '
            'Diện tích hình thoi $ABOF$ là: $S_{ABOF} = \\dfrac{1}{2} \\cdot OA \\cdot BF = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.'
            % (cv, oa, oa, bf_str, kq_str)
        )
    return pack_short_ans(noidungcauhoi, kq_str, loigiai)
