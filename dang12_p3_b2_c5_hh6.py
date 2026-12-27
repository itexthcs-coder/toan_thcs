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

def bt_dang12_p3_b2_c5_hh6(self):
    # Dạng 12: Bài toán ngược gấp giấy chữ nhật 2 lần cắt 4 góc tạo hình chữ thập đối xứng tâm O, tìm chu vi hoặc cạnh (TikZ)
    a = random.choice([6, 8, 10])
    b = random.choice([4, 5, 6, 7])
    u = random.choice([2, 3])
    v = random.choice([1, 2])
    while u >= a:
        u = 2
    while v >= b:
        v = 1
    L = 2 * a
    W = 2 * b
    area_rem = L * W - 4 * u * v
    ask_perim = random.choice([True, False])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(3.8,0)--(3.8,2.4)--(0,2.4)--cycle;\n'
        '\\fill[black!18] (2.2,1.3)--(3.8,1.3)--(3.8,2.4)--(2.2,2.4)--cycle;\n'
        '\\draw[line width=1pt, dashed] (2.2,2.4)--(2.2,1.3)--(3.8,1.3);\n'
        '\\draw[line width=1.4pt] (0,0)--(0,2.4);\n'
        '\\draw[line width=1.4pt] (0,0)--(3.8,0);\n'
        '\\fill (0,0) circle (1.3pt) node[above right=1pt] {$O$};\n'
        '\\node at (3.0,1.85) {Cắt bỏ};\n'
        '\\draw[<->, thin] (2.2,2.65)--(3.8,2.65) node[midway, above] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (4.05,1.3)--(4.05,2.4) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (0,-0.35)--(3.8,-0.35) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (u, v, a)
    )

    if ask_perim:
        cv = 2 * (L + W)
        kq_str = str(cv)
        noidungcauhoi = (
            'Từ một tờ giấy hình chữ nhật, bạn Hà gấp đôi hai lần liên tiếp theo hai nếp gấp vuông góc tại tâm đối xứng $O$ để được một hình chữ nhật nhỏ chiều dài $%s\\text{ cm}$, rồi cắt bỏ phần hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ ở góc ngoài (như hình vẽ) và mở hết giấy ra được hình chữ thập có diện tích bằng $%s\\text{ cm}^2$. Chu vi của hình chữ thập thu được bằng bao nhiêu xăng-ti-mét?\n%s'
            % (a, u, v, area_rem, tikz)
        )
        loigiai = (
            'Phần hình chữ thập có $4$ lớp giấy nên tổng diện tích $4$ góc bị cắt bỏ là: $4 \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Diện tích tờ giấy chữ nhật ban đầu là: $%s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Chiều dài tờ giấy ban đầu là $2 \\cdot %s = %s\\text{ cm}$, nên chiều rộng tờ giấy ban đầu là: $\\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\'
            'Khi cắt ở $4$ góc chữ nhật, mỗi góc lõm vào giúp tổng độ dài đường viền không đổi so với hình chữ nhật ban đầu.\\\\'
            'Vậy chu vi hình chữ thập thu được bằng chu vi tờ giấy ban đầu: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (u, v, 4 * u * v, area_rem, 4 * u * v, L * W, a, L, L * W, L, W, L, W, kq_str, kq_str)
        )
    else:
        kq_str = str(W)
        noidungcauhoi = (
            'Từ một tờ giấy hình chữ nhật, bạn Hà gấp đôi hai lần liên tiếp theo hai nếp gấp vuông góc tại tâm đối xứng $O$ để được một hình chữ nhật nhỏ chiều dài $%s\\text{ cm}$, rồi cắt bỏ phần hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ ở góc ngoài (như hình vẽ) và mở hết giấy ra được hình chữ thập có diện tích bằng $%s\\text{ cm}^2$. Chiều rộng ban đầu của tờ giấy hình chữ nhật bằng bao nhiêu xăng-ti-mét?\n%s'
            % (a, u, v, area_rem, tikz)
        )
        loigiai = (
            'Tổng diện tích $4$ góc bị cắt bỏ ở $4$ lớp là: $4 \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Diện tích tờ giấy chữ nhật ban đầu là: $%s + %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vì gấp đôi theo chiều dài nên chiều dài ban đầu của tờ giấy là $2 \\cdot %s = %s\\text{ cm}$.\\\\'
            'Chiều rộng ban đầu của tờ giấy là: $\\dfrac{%s}{%s} = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (u, v, 4 * u * v, area_rem, 4 * u * v, L * W, a, L, L * W, L, kq_str, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
