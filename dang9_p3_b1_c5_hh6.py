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

def bt_dang9_p3_b1_c5_hh6(self):
    # Dạng 9: Tính diện tích hình sau khi bổ sung ít nhất số ô vuông để đối xứng qua trục d (TikZ)
    # Moi o vuong nho canh a = 0,5 cm -> dien tich 1 o = 0,25 cm^2!
    # Tong so o sau khi hoan thien chia cho 4 nam trong [1,5..9,5] -> tong_o in {6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26}
    mau = random.choice(['m3', 'm4', 'm5', 'm6', 'm7'])
    if mau == 'm3':
        cells = [(0.5, 0.5), (1.0, 0.5), (0.5, 1.0)]
        k = 3
        tong_o = 6
    elif mau == 'm4':
        cells = [(0.5, 0.5), (1.0, 0.5), (1.0, 1.0), (1.0, 1.5)]
        k = 4
        tong_o = 8
    elif mau == 'm5':
        cells = [(0.5, 0.5), (0.5, 1.0), (1.0, 1.0), (1.0, 1.5), (0.0, 1.0)]
        k = 5
        tong_o = 10
    elif mau == 'm6':
        cells = [(0.5, 0.5), (1.0, 0.5), (0.5, 1.0), (1.0, 1.0), (1.0, 1.5), (0.0, 0.5)]
        k = 6
        tong_o = 12
    else:
        # 7 o ben trai + 1 o san doi xung ben phai -> tong 14 o! (chon don gian 7 o ben trai)
        cells = [(0.0, 0.5), (0.5, 0.5), (1.0, 0.5), (0.5, 1.0), (1.0, 1.0), (1.0, 1.5), (0.5, 1.5)]
        k = 7
        tong_o = 14

    s_o = Decimal('0.25')
    dt_sau = Decimal(tong_o) * s_o
    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')
    kq_str = fmt(dt_sau)

    fills = ''.join([
        '\\fill[black!25] (%s,%s) rectangle (%s,%s);\n\\draw[line width=0.9pt] (%s,%s) rectangle (%s,%s);\n'
        % (x, y, x + 0.5, y + 0.5, x, y, x + 0.5, y + 0.5)
        for x, y in cells
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.5cm, black!30, very thin] (0,0) grid (3.0,2.5);\n'
        '%s'
        '\\draw[line width=1.1pt, dashed] (1.5,-0.25)--(1.5,2.75) node[above] {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (fills)
    )

    noidungcauhoi = (
        'Trên lưới ô vuông mà mỗi ô vuông nhỏ có cạnh dài $0,5\\text{ cm}$, cho phần hình tô xám gồm $%s$ ô nằm hoàn toàn bên trái đường thẳng $d$ (như hình vẽ). Nếu tô thêm ít nhất số ô vuông nhỏ ở bên phải $d$ để thu được một hình hoàn chỉnh nhận $d$ làm trục đối xứng thì diện tích của hình hoàn chỉnh đó bằng bao nhiêu xăng-ti-mét vuông?\n%s'
        % (k, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Vì cả $%s$ ô tô xám ban đầu đều nằm bên trái đường thẳng $d$ nên cần tô thêm ít nhất $%s$ ô đối xứng bên phải $d$.\\\\'
        'Tổng số ô của hình hoàn chỉnh là: $%s + %s = %s$ (ô).\\\\'
        'Diện tích của mỗi ô vuông nhỏ là: $0,5 \\cdot 0,5 = 0,25\\text{ (cm}^2\\text{)}$.\\\\'
        'Diện tích của hình đối xứng hoàn chỉnh là: $%s \\cdot 0,25 = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (k, k, k, k, tong_o, tong_o, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
