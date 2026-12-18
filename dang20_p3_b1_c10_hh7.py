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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang20_p3_b1_c10_hh7(self):
    combos = [
        (6, 3.0, 18, 0.5, 2.5),
        (6, 3.0, 36, 1.0, 2.0),
        (5, 2.0, 25, 1.0, 2.0),
        (8, 4.0, 32, 0.5, 3.5),
        (8, 3.0, 48, 0.75, 4.25),
        (4, 1.5, 16, 1.0, 1.5),
        (5, 2.5, 30, 1.2, 1.3)
    ]
    a, h1, N, dh, gap = random.choice(combos)
    h1_s = fmt_num(h1)
    dh_s = fmt_num(dh)
    h2_s = fmt_num(h1 + dh)
    gap_s = fmt_num(gap)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.8,0);\n'
        '\\coordinate (D) at (3.8,1.0);\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B1) at (0,2.8);\n'
        '\\coordinate (C1) at (2.8,2.8);\n'
        '\\coordinate (D1) at (3.8,3.8);\n'
        '\\coordinate (A1) at (1.0,3.8);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\draw[line width=0.8pt, dashed] (0,1.4)--(2.8,1.4)--(3.8,2.4);\n'
        '\\node[below] at (1.4,0) {$%s\\text{ dm}$};\n'
        '\\node[left] at (0,0.7) {$%s\\text{ dm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), h1_s)

    noidungcauhoi = (
        '''Một cái thùng hình lập phương cạnh $%s\\text{ dm}$ đang chứa nước ở độ sâu $%s\\text{ dm}$ (như hình vẽ). Người ta thả $%s$ viên gạch đặc dạng hình hộp chữ nhật có chiều dài $2\\text{ dm}$, chiều rộng $1\\text{ dm}$ và chiều cao $0,5\\text{ dm}$ vào thùng (toàn bộ gạch ngập trong nước và hút nước không đáng kể).
%s
Hỏi sau khi thả gạch, nước trong thùng dâng lên còn cách miệng thùng bao nhiêu đêximét?'''
        % (str(a), h1_s, str(N), tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % gap_s
    loigiai = (
        '''Thể tích của mỗi viên gạch là $2 \\cdot 1 \\cdot 0,5 = 1\\text{ dm}^3$, nên tổng thể tích của $%s$ viên gạch là $%s\\text{ dm}^3$.\\\\
Diện tích đáy thùng hình lập phương là $%s^2 = %s\\text{ dm}^2$.\\\\
Mực nước dâng thêm một đoạn là $\\dfrac{%s}{%s} = %s\\text{ dm}$.\\\\
Độ cao mực nước lúc sau là $%s + %s = %s\\text{ dm}$.\\\\
Vậy mặt nước lúc sau còn cách miệng thùng là $%s - %s = %s\\text{ dm}$.'''
        % (str(N), str(N), str(a), str(a * a), str(N), str(a * a), dh_s, h1_s, dh_s, h2_s, str(a), h2_s, gap_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
