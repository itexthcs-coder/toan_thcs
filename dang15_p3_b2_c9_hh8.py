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
def bt_dang15_p3_b2_c9_hh8(self):
    # Dạng 15: Tính độ dài đoạn thẳng đi qua giao điểm ba đường phân giác và song song với cạnh đáy
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bo_tam_giac = [
            (12, 18, 15, 10),
            (10, 14, 12, 8),
            (15, 21, 18, 12),
            (8, 12, 10, 6),
            (14, 22, 18, 12),
            (16, 20, 18, 12)
        ]
        ab, ac, bc, mn = random.choice(bo_tam_giac)

        noidungcauhoi = ('''Cho $\\triangle ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Gọi $I$ là giao điểm của ba đường phân giác trong của $\\triangle ABC$. Qua $I$ kẻ đường thẳng song song với $BC$ cắt hai cạnh $AB, AC$ lần lượt tại $M$ và $N$ (như hình vẽ). Tính độ dài đoạn thẳng $MN$ (đơn vị: $\\text{cm}$).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (1.8,3.4);
    \\coordinate (B) at (0,0);
    \\coordinate (C) at (4.6,0);
    \\coordinate (M) at ($(A)!0.667!(B)$);
    \\coordinate (N) at ($(A)!0.667!(C)$);
    \\coordinate (I) at ($(M)!0.45!(N)$);
    \\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N) (B)--(I) (C)--(I);
    \\fill (A) circle (1pt) node[above] {$A$};
    \\fill (B) circle (1pt) node[left] {$B$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\fill (M) circle (1pt) node[left] {$M$};
    \\fill (N) circle (1pt) node[right] {$N$};
    \\fill (I) circle (1pt) node[above] {$I$};
\\end{tikzpicture}
\\end{center}'''
                         % (ab, ac, bc))

        dapan = '\\shortans[0]{$%s$}\n' % mn

        loigiai = ('''Vì $I$ là giao điểm ba đường phân giác trong của $\\triangle ABC$ nên $BI$ là tia phân giác của $\\widehat{ABC}$ và $CI$ là tia phân giác của $\\widehat{ACB}$.\\\\
Do đó $\\widehat{MBI} = \\widehat{IBC}$ và $\\widehat{NCI} = \\widehat{ICB}$.\\\\
Mặt khác, $MN // BC$ nên $\\widehat{MIB} = \\widehat{IBC}$ và $\\widehat{NIC} = \\widehat{ICB}$ (các cặp góc so le trong).\\\\
Suy ra $\\widehat{MBI} = \\widehat{MIB}$ và $\\widehat{NCI} = \\widehat{NIC}$, nên $\\triangle MBI$ cân tại $M$ và $\\triangle NCI$ cân tại $N$.\\\\
Vì vậy $MB = MI$ và $NC = NI$, suy ra $MN = MI + NI = MB + NC$.\\\\
Đặt $MN = x\\text{ (cm)}$ ($0 < x < %s$), ta có $MB + NC = x\\text{ (cm)}$.\\\\
Vì $MN // BC$ nên $\\triangle AMN \\backsim \\triangle ABC$ (góc -- góc), suy ra:\\\\
$\\dfrac{AM}{AB} = \\dfrac{AN}{AC} = \\dfrac{MN}{BC} = \\dfrac{x}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta được:\\\\
$\\dfrac{x}{%s} = \\dfrac{AM}{AB} = \\dfrac{AN}{AC} = \\dfrac{AM + AN}{AB + AC} = \\dfrac{(AB - MB) + (AC - NC)}{AB + AC} = \\dfrac{AB + AC - (MB + NC)}{AB + AC} = \\dfrac{%s + %s - x}{%s + %s} = \\dfrac{%s - x}{%s}$.\\\\
Giải phương trình $\\dfrac{x}{%s} = \\dfrac{%s - x}{%s}$, ta được $%s x = %s(%s - x) \\Leftrightarrow %s x = %s \\Leftrightarrow x = %s\\text{ (cm)}$.\\\\
Vậy $MN = %s\\text{ cm}$.'''
                   % (bc, bc, bc, ab, ac, ab, ac, ab + ac, ab + ac,
                      bc, ab + ac, ab + ac, ab + ac, bc, ab + ac, ab + ac + bc, bc * (ab + ac), mn, mn))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
