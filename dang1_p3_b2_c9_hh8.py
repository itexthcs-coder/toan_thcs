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


def format_vn(val):
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    d = Decimal(str(val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s = format(d, 'f').rstrip('0').rstrip('.')
    return s.replace('.', ',')
def bt_dang1_p3_b2_c9_hh8(self):
    # Dạng 1: Xác định tỉ số đồng dạng của hai tam giác từ tỉ lệ ba cạnh và chu vi
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bo_canh = [(2, 3, 4), (3, 4, 5), (3, 5, 6), (4, 5, 6), (2, 4, 5)]
        p1, p2, p3 = random.choice(bo_canh)
        k1 = random.choice([2, 3, 4])
        k2 = random.choice([3, 4, 5, 6])
        while k1 == k2 or (k1 * 100) % k2 != 0:
            k1 = random.choice([2, 3, 4, 6])
            k2 = random.choice([4, 5, 8, 10])

        ab = p1 * k1
        ac = p2 * k1
        bc = p3 * k1

        mn = p1 * k2
        np_val = p2 * k2
        pm = p3 * k2
        chu_vi_mnp = mn + np_val + pm

        ratio = Decimal(k1) / Decimal(k2)
        kq = ratio.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq_str = format(kq, 'f').rstrip('0').rstrip('.').replace('.', ',')

        noidungcauhoi = ('''Cho $\\triangle ABC$ và $\\triangle MNP$ có các thông số được cho trong bảng sau:
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
Tam giác & Cạnh thứ nhất & Cạnh thứ hai & Cạnh thứ ba & Chu vi \\\\
\\hline
$\\triangle ABC$ & $AB = %s\\text{ cm}$ & $AC = %s\\text{ cm}$ & $BC = %s\\text{ cm}$ & Chưa biết \\\\
\\hline
$\\triangle MNP$ & $MN$ & $NP$ & $PM$ & $%s\\text{ cm}$ \\\\
\\hline
\\end{tabular}
\\end{center}
Biết độ dài ba cạnh của $\\triangle MNP$ tỉ lệ với $%s : %s : %s$ theo đúng thứ tự $MN, NP, PM$. Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle MNP$ bằng bao nhiêu? (Kết quả viết dưới dạng số thập phân).'''
                         % (ab, ac, bc, chu_vi_mnp, p1, p2, p3))

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

        loigiai = ('''Vì độ dài ba cạnh của $\\triangle MNP$ tỉ lệ với $%s : %s : %s$ theo thứ tự $MN, NP, PM$ nên ta có:\\\\
$\\dfrac{MN}{%s} = \\dfrac{NP}{%s} = \\dfrac{PM}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta được:\\\\
$\\dfrac{MN}{%s} = \\dfrac{NP}{%s} = \\dfrac{PM}{%s} = \\dfrac{MN + NP + PM}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$.\\\\
Suy ra $MN = %s\\text{ cm}$, $NP = %s\\text{ cm}$, $PM = %s\\text{ cm}$.\\\\
Xét $\\triangle ABC$ và $\\triangle MNP$ có:\\\\
$\\dfrac{AB}{MN} = \\dfrac{%s}{%s} = %s$; $\\dfrac{AC}{NP} = \\dfrac{%s}{%s} = %s$; $\\dfrac{BC}{PM} = \\dfrac{%s}{%s} = %s$.\\\\
Do đó $\\dfrac{AB}{MN} = \\dfrac{AC}{NP} = \\dfrac{BC}{PM} = %s$.\\\\
Vậy $\\triangle ABC \\backsim \\triangle MNP$ (cạnh -- cạnh -- cạnh) với tỉ số đồng dạng bằng $%s$.'''
                   % (p1, p2, p3, p1, p2, p3,
                      p1, p2, p3, p1, p2, p3, chu_vi_mnp, p1 + p2 + p3, k2,
                      mn, np_val, pm,
                      ab, mn, kq_str, ac, np_val, kq_str, bc, pm, kq_str,
                      kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
