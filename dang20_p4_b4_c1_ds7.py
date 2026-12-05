# -*- coding: utf-8 -*-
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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.10f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, sp.Rational):
        if val.q == 1:
            return str(val.p)
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.p), val.q)
        return '\\dfrac{%s}{%s}' % (val.p, val.q)
    return str(val)

def fmt_honso(val):
    p, q = val.p, val.q
    if q == 1:
        return str(p)
    sign = '-' if p < 0 else ''
    ap = abs(p)
    whole = ap // q
    rem = ap % q
    if whole == 0:
        return '%s\\dfrac{%s}{%s}' % (sign, rem, q)
    return '%s%s\\dfrac{%s}{%s}' % (sign, whole, rem, q)

def fmt_paren(s):
    if s.startswith('-'):
        return '\\left(%s\\right)' % s
    return s

def bt_dang20_p4_b4_c1_ds7(self):
    # Dạng 20: Bài toán thực tế liên môn Địa lý - Vật lý về thay đổi nhiệt độ theo độ cao (có hình TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        h_tram = random.choice([1000, 1200, 1400, 1500])
        t_tram = random.choice([Decimal('15.6'), Decimal('16.5'), Decimal('18.0'), Decimal('14.4')])
        chenh_cao = random.choice([2500, 3000, 3200, 3500]) # chia hết cho 100
        giam_moi_100 = Decimal('0.6')

        giam_nhiet = (Decimal(chenh_cao) / Decimal(100)) * giam_moi_100
        t_dinh = t_tram - giam_nhiet
        h_dinh = h_tram + chenh_cao

        noidungcauhoi = ('''Trong tầng đối lưu của khí quyển, cứ lên cao thêm $100\\text{ m}$ thì nhiệt độ không khí giảm đi khoảng $0,6^\\circ\\text{C}$. Một nhóm leo núi bắt đầu xuất phát từ trạm dừng chân $A$ ở độ cao $%s\\text{ m}$ so với mực nước biển, nơi có nhiệt độ đo được là $%s^\\circ\\text{C}$. Khi nhóm leo lên đến đỉnh núi $B$, nhiệt kế chỉ $%s^\\circ\\text{C}$ như hình minh họa. Hỏi đỉnh núi $B$ cao bao nhiêu mét so với mực nước biển?\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (O) at (0,0);
    \\coordinate (M) at (6,0);
    \\coordinate (B) at (3.5,3);
    \\coordinate (A) at (2.1,1.2);
    \\draw[line width=1pt] (O)--(M);
    \\draw[line width=1pt] (1.2,0)--(B)--(5.2,0);
    \\draw[line width=1pt, dashed] (A)--(0.5,1.2) (B)--(0.5,3);
    \\fill (A) circle (1pt) node[right] {Trạm $A$ ($%s^\\circ\\text{C}$)};
    \\fill (B) circle (1pt) node[above] {Đỉnh $B$ ($%s^\\circ\\text{C}$)};
    \\node[left] at (0.5,1.2) {$%s\\text{ m}$};
    \\node[left] at (0.5,3) {$?\\text{ m}$};
    \\node[below] at (3,0) {Mực nước biển ($0\\text{ m}$)};
\\end{tikzpicture}
\\end{center}'''
                         % (h_tram, fmt_vn(t_tram), fmt_vn(t_dinh),
                            fmt_vn(t_tram), fmt_vn(t_dinh), h_tram))

        loigiai = ('''Độ chênh lệch nhiệt độ giữa trạm dừng chân $A$ và đỉnh núi $B$ là:\\\\
$$%s - (%s) = %s + %s = %s \\text{ } (^\\circ\\text{C}).$$\\\\
Độ cao của đỉnh núi $B$ cao hơn so với trạm dừng chân $A$ là:\\\\
$$\\left(%s : 0,6\\right) \\cdot 100 = %s \\cdot 100 = %s \\text{ (m)}.$$\\\\
Độ cao của đỉnh núi $B$ so với mực nước biển là:\\\\
$$%s + %s = %s \\text{ (m)}.$$\\\\
Vậy đỉnh núi $B$ cao $%s\\text{ m}$ so với mực nước biển.'''
                   % (fmt_vn(t_tram), fmt_vn(t_dinh), fmt_vn(t_tram), fmt_vn(abs(t_dinh)), fmt_vn(giam_nhiet),
                      fmt_vn(giam_nhiet), chenh_cao // 100, chenh_cao,
                      h_tram, chenh_cao, h_dinh,
                      h_dinh))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
