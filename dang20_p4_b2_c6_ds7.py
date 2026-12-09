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

def bt_dang20_p4_b2_c6_ds7(self):
    # Dạng 20: Bài toán thực tế - Thống kê kết quả thi đua hoa điểm tốt
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a, b, c = random.sample([4, 5, 6, 7, 8], 3)
        k = random.choice([4, 5, 6, 7])
        h1, h2, h3 = a * k, b * k, c * k
        dk_val = 2 * h1 + h2 - h3
        mau_chung = 2 * a + b - c

        bang = ("""\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
\\textbf{Đơn vị} & Tổ 1 & Tổ 2 & Tổ 3 \\\\
\\hline
\\textbf{Tỉ lệ số hoa điểm tốt} & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}""" % (a, b, c))

        noidungcauhoi = ("""Ba tổ của lớp 7A thi đua giành hoa điểm tốt trong tháng với tỉ lệ số hoa điểm tốt được cho trong bảng sau:\\\\
%s
Biết rằng hai lần số hoa của tổ 1 cộng với số hoa của tổ 2 nhiều hơn số hoa của tổ 3 là $%s$ bông. Hỏi mỗi tổ giành được bao nhiêu hoa điểm tốt?"""
                         % (bang, dk_val))

        loigiai = ("""Gọi số hoa điểm tốt của tổ 1, tổ 2 và tổ 3 lần lượt là $x, y, z$ (bông hoa, $x, y, z \\in \\mathbb{N}^*$).\\\\
Theo đề bài, số hoa điểm tốt của ba tổ tỉ lệ với $%s; %s; %s$ nên ta có: $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$ và $2x + y - z = %s$.\\\\
Ta có: $\\frac{x}{%s} = \\frac{2x}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:
$$\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s} = \\frac{2x}{%s} = \\frac{2x + y - z}{%s + %s - %s} = \\frac{%s}{%s} = %s.$$
Suy ra $x = %s \\cdot %s = %s$ (bông); $y = %s \\cdot %s = %s$ (bông); $z = %s \\cdot %s = %s$ (bông).\\\\
Vậy tổ 1, tổ 2, tổ 3 lần lượt giành được $%s$ bông, $%s$ bông và $%s$ bông hoa điểm tốt."""
                   % (a, b, c, a, b, c, dk_val,
                      a, 2 * a,
                      a, b, c, 2 * a, 2 * a, b, c, dk_val, mau_chung, k,
                      k, a, h1, k, b, h2, k, c, h3,
                      h1, h2, h3))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
