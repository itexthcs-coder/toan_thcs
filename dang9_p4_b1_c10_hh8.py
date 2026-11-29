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


def bt_dang9_p4_b1_c10_hh8(self):
    # Dạng 9: Tính diện tích xung quanh khi biết chiều cao hình chóp và cạnh đáy
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        # Chọn k nguyên dương sao cho a = 6*k => OH = k*sqrt(3), OH^2 = 3*k^2
        # Chọn SO và d nguyên sao cho d^2 - SO^2 = 3*k^2
        # Ví dụ: k=2 => a=12, OH=2*sqrt(3), OH^2=12 => SO=8, d=sqrt(76) hoặc chọn k=1 => a=6, OH^2=3 => SO=1, d=2 hoặc SO=11, d=sqrt(124)
        # Để d đẹp nguyên: k=2 => 3*k^2 = 12 = 4^2 - 2^2 (SO=2, d=4) hoặc 8^2 - ...
        # k=4 => a=24, OH=4*sqrt(3), OH^2=48 => 48 = 7^2 - 1^2 (SO=1, d=7) hoặc 8^2 - 4^2 (SO=4, d=8) hoặc 13^2 - 11^2 (SO=11, d=13)
        # k=2 => a=12, OH=2*sqrt(3), OH^2=12 => 12 = 4^2 - 2^2 (SO=2, d=4)
        # k=6 => a=36, OH=6*sqrt(3), OH^2=108 => 108 = 12^2 - 6^2 (SO=6, d=12) hoặc 18^2 - 14^2...
        bo_so = [
            (12, 2, 2, 4),
            (24, 4, 4, 8),
            (24, 4, 11, 13),
            (36, 6, 6, 12),
            (18, 3, 3, 6),
            (30, 5, 5, 10)
        ]
        a, k, so, d = random.choice(bo_so)
        oh_sq = 3 * (k**2)
        p = (3 * a) // 2
        sxq = p * d

        hinh_ve = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (M) at (0,0);
\\coordinate (N) at (2,-1.5);
\\coordinate (P) at (5,0);
\\coordinate (I) at ($(N)!0.5!(P)$);
\\coordinate (K) at ($(M)!0.5!(N)$);
\\coordinate (O) at (intersection of M--I and P--K);
\\coordinate (S) at ($(O)+(0,3.8)$);
\\draw[line width=1pt] (S)--(M) (S)--(N) (S)--(P) (M)--(N)--(P) (S)--(I);
\\draw[line width=1pt, dashed] (M)--(P) (M)--(I) (P)--(K) (S)--(O);
\\fill (M) circle (1pt) node[left] {$M$};
\\fill (N) circle (1pt) node[below] {$N$};
\\fill (P) circle (1pt) node[right] {$P$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (I) circle (1pt) node[below right] {$I$};
\\fill (O) circle (1pt) node[below] {$O$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Hình chóp tam giác đều $S.MNP$ có cạnh đáy bằng $%s\\text{ cm}$, chiều cao $SO = %s\\text{ cm}$. Biết khoảng cách từ chân đường cao $O$ đến trung điểm $I$ của cạnh $NP$ bằng $%s\\sqrt{3}\\text{ cm}$, hãy tính độ dài trung đoạn $SI$ và diện tích xung quanh của hình chóp.\\\\
%s''' % (a, so, k, hinh_ve))

        loigiai = ('''Vì $SO$ là đường cao của hình chóp tam giác đều $S.MNP$ nên $SO \\perp (MNP)$, suy ra tam giác $SOI$ vuông tại $O$.\\\\
Áp dụng định lí Pythagore vào tam giác $SOI$ vuông tại $O$, ta có:\\\\
$SI^2 = SO^2 + OI^2$\\\\
$SI^2 = %s^2 + (%s\\sqrt{3})^2 = %s + %s = %s$\\\\
$SI = %s\\text{ (cm)}$.\\\\
Vậy độ dài trung đoạn của hình chóp là $d = SI = %s\\text{ cm}$.\\\\
Nửa chu vi mặt đáy của hình chóp tam giác đều $S.MNP$ là:\\\\
$p = \\frac{3 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình chóp tam giác đều $S.MNP$ là:\\\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.''' % (
            so, k, so**2, oh_sq, d**2,
            d, d,
            a, p,
            p, d, sxq
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
