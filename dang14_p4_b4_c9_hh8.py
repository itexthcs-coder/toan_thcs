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

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang14_p4_b4_c9_hh8(self):
    # Dạng 14: Bất đẳng thức diện tích và đồng dạng khi tam giác vuông cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bc = random.choice([8, 10, 12, 16, 20])
        ah_max = bc // 2
        s_max = Fraction(bc * ah_max, 2)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (-2.8,0);\n'
            '\\coordinate (C) at (2.8,0);\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (A) at (0,2.8);\n'
            '\\coordinate (M) at (-1.4,0);\n'
            '\\coordinate (N) at (1.4,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(M) (A)--(N);\n'
            '\\draw (A) rectangle ($(A)+(0.22,-0.22)$);\n'
            '\\draw (H) rectangle ($(H)+(0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ vuông tại $A$ có cạnh huyền $BC = %s\\text{ cm}$ cố định. Kẻ đường cao $AH$ ($H \\in BC$). Gọi $M, N$ lần lượt là trung điểm của $HB$ và $HC$.\\\\
a) Chứng minh rằng nếu $\\Delta ABC$ vuông cân tại $A$ thì $\\Delta AMH \\backsim \\Delta CNH$.\\\\
b) Tìm giá trị lớn nhất của tổng diện tích hai tam giác vuông $\\Delta AHB$ và $\\Delta AHC$ khi đỉnh $A$ thay đổi.'''
            % (bc)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Khi $\\Delta ABC$ vuông cân tại $A$ thì đường cao $AH$ đồng thời là đường trung tuyến nên $HB = HC = \\dfrac{BC}{2}$.\\\\
Vì $M, N$ lần lượt là trung điểm của $HB$ và $HC$ nên $HM = \\dfrac{HB}{2}$ và $HN = \\dfrac{HC}{2}$, suy ra $HM = HN$.\\\\
Xét hai tam giác vuông $\\Delta AMH$ (vuông tại $H$) và $\\Delta CNH$ (vuông tại $H$) có:\\\\
$\\dfrac{AH}{CH} = \\dfrac{AH}{BH} = 1$ và $\\dfrac{HM}{HN} = 1$.\\\\
Suy ra $\\dfrac{AH}{CH} = \\dfrac{HM}{HN}$, do đó $\\Delta AMH \\backsim \\Delta CNH$ (hai cạnh góc vuông tỉ lệ).
\\item Tổng diện tích hai tam giác vuông $\\Delta AHB$ và $\\Delta AHC$ chính là diện tích $\\Delta ABC$:\\\\
$S = S_{\\Delta AHB} + S_{\\Delta AHC} = S_{\\Delta ABC} = \\dfrac{1}{2} AH \\cdot BC$.\\\\
Gọi $O$ là trung điểm của cạnh huyền $BC$. Trong $\\Delta ABC$ vuông tại $A$, đường trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền nên $AO = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\
Mặt khác, theo quan hệ giữa đường vuông góc và đường xiên, ta luôn có $AH \\le AO = %s\\text{ cm}$ (dấu bằng xảy ra khi $H \\equiv O$, tức $\\Delta ABC$ vuông cân tại $A$).\\\\
Vậy giá trị lớn nhất của tổng diện tích là:\\\\
$S_{\\max} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (hinh_ve, bc, ah_max, ah_max, ah_max, bc, fmt_vn(s_max))
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
