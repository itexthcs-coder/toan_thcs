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
        s = format(val.normalize(), 'f') if '.' in format(val, 'f') else format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)

def bt_dang12_p4_b3_c6_ds7(self):
    # Dạng 12: Bài toán hình học - Tính độ dài ba cạnh tam giác tỉ lệ thuận với ba số cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_canh = [(3, 4, 5), (4, 5, 6), (3, 5, 6), (5, 6, 7), (4, 6, 7)]
        p1, p2, p3 = random.choice(bo_canh)
        k = random.randint(4, 12)
        chu_vi = k * (p1 + p2 + p3)
        c1, c2, c3 = k * p1, k * p2, k * p3

        noidungcauhoi = ('''Một tam giác $ABC$ có chu vi bằng $%s\\text{ cm}$ và độ dài ba cạnh $AB, BC, CA$ lần lượt tỉ lệ thuận với $%s; %s; %s$. Tính độ dài mỗi cạnh của tam giác $ABC$.\\*
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (0,0);
\\coordinate (C) at (5,0);
\\coordinate (A) at (1.8,2.6);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\end{tikzpicture}
\\end{center}''' % (chu_vi, p1, p2, p3))

        loigiai = ('''Gọi độ dài ba cạnh $AB, BC, CA$ của tam giác $ABC$ lần lượt là $x, y, z$ ($\\text{cm}$, $x, y, z > 0$).\\\\
Vì chu vi của tam giác $ABC$ bằng $%s\\text{ cm}$ nên $x + y + z = %s$.\\\\
Vì độ dài ba cạnh $AB, BC, CA$ lần lượt tỉ lệ thuận với $%s; %s; %s$ nên ta có:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}$$
Áp dụng tính chất của dãy tỉ số bằng nhau, ta được:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{x + y + z}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$$
Suy ra:\\\\
$x = %s \\cdot %s = %s$ (thỏa mãn);\\\\
$y = %s \\cdot %s = %s$ (thỏa mãn);\\\\
$z = %s \\cdot %s = %s$ (thỏa mãn).\\\\
Vậy độ dài ba cạnh $AB, BC, CA$ của tam giác $ABC$ lần lượt là $%s\\text{ cm}$, $%s\\text{ cm}$ và $%s\\text{ cm}$.''' % (
            chu_vi, chu_vi,
            p1, p2, p3,
            p1, p2, p3,
            p1, p2, p3, p1, p2, p3, chu_vi, p1 + p2 + p3, k,
            k, p1, c1,
            k, p2, c2,
            k, p3, c3,
            c1, c2, c3
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
