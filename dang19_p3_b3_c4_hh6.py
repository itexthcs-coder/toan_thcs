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

def bt_dang19_p3_b3_c4_hh6(self):
    # Tổng tiền công = (S_hoa * p1 + S_co * p2) nghìn đồng, quy về triệu đồng nằm trong [2,00; 9,95] (<= 4 ký tự)
    bm = randint(4, 7)
    mc = randint(5, 8)
    bc = bm + mc
    ab = randint(6, 10)
    p1 = random.choice([40, 50, 60])
    p2 = random.choice([30, 40])
    s_hoa = mc * ab
    s_co = bm * ab
    tong_nghin = s_hoa * p1 + s_co * p2
    trieu = Fraction(tong_nghin, 1000)
    while trieu > Fraction(999, 100) or len(fmt_dec(trieu)) > 4:
        bm = randint(4, 6)
        mc = randint(5, 7)
        bc = bm + mc
        ab = randint(6, 9)
        p1 = 50
        p2 = 40
        s_hoa = mc * ab
        s_co = bm * ab
        tong_nghin = s_hoa * p1 + s_co * p2
        trieu = Fraction(tong_nghin, 1000)
    kq_str = fmt_dec(trieu)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (D) at (4.0,0);\n'
        '\\coordinate (C) at (4.0,2.0); \\coordinate (B) at (0,2.0);\n'
        '\\coordinate (M) at (1.7,2.0); \\coordinate (N) at (2.3,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M) (C)--(N);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$}; \\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[left] at (0,1.0) {$%s\\text{ m}$};\n'
        '\\node[above] at (0.85,2.0) {$%s\\text{ m}$};\n'
        '\\node[above] at (2.85,2.0) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (ab, bm, mc)
    )

    noidungcauhoi = (
        'Trên một mảnh đất hình chữ nhật $ABCD$ có chiều rộng $AB = %s\\text{ m}$, chiều dài $BC = %s\\text{ m}$, '
        'người ta lấy $M$ trên $BC$ và $N$ trên $AD$ sao cho $BM = ND = %s\\text{ m}$ và $MC = AN = %s\\text{ m}$ (như hình vẽ). '
        'Phần hình bình hành $AMCN$ dùng để trồng hoa, phần còn lại trồng cỏ. '
        'Biết tiền công trồng mỗi mét vuông hoa là $%s\\,000$ đồng và trồng mỗi mét vuông cỏ là $%s\\,000$ đồng. '
        'Tổng tiền công cần chi trả để trồng hết mảnh đất bằng bao nhiêu triệu đồng?\n%s' % (ab, bc, bm, mc, p1, p2, tikz)
    )

    loigiai = (
        'Diện tích hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\ '
        'Diện tích phần đất hình bình hành $AMCN$ trồng hoa là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\ '
        'Diện tích phần đất còn lại trồng cỏ là: $%s - %s = %s\\text{ (m}^2\\text{)}$.\\\\ '
        'Tổng tiền công cần trả là: $%s \\cdot %s\\,000 + %s \\cdot %s\\,000 = %s\\,000$ đồng $= %s$ (triệu đồng).'
        % (ab, bc, ab * bc, mc, ab, s_hoa, ab * bc, s_hoa, s_co, s_hoa, p1, s_co, p2, fmt_int(tong_nghin), kq_str)
    )
    return pack_short_ans(noidungcauhoi, kq_str, loigiai)
