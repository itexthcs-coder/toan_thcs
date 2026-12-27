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

def bt_dang11_p3_b2_c5_hh6(self):
    # Dạng 11: Gấp giấy vuông 3 lần thành tam giác vuông 8 lớp tại O rồi cắt góc, tính diện tích phần còn lại (TikZ)
    a = random.choice([6, 8, 10, 12, 14])
    u = random.choice([2, 3, 4])
    v = random.choice([2, 3, 4])
    while u >= a - 1:
        u = 2
    while v >= a - 1:
        v = 2
    L = 2 * a
    area_rem = 4 * a * a - 4 * u * v
    kq_str = str(area_rem)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(3.0,0)--(3.0,3.0)--cycle;\n'
        '\\fill[black!18] (1.9,0)--(3.0,0)--(3.0,1.4)--cycle;\n'
        '\\draw[line width=1pt, dashed] (1.9,0)--(3.0,1.4);\n'
        '\\fill (0,0) circle (1.3pt) node[left] {$O$};\n'
        '\\node at (2.7,0.35) {Bỏ};\n'
        '\\draw[<->, thin] (1.9,-0.28)--(3.0,-0.28) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (0,-0.82)--(3.0,-0.82) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (3.3,0)--(3.3,1.4) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (u, a, v)
    )

    noidungcauhoi = (
        'Từ một tờ giấy hình vuông cạnh $%s\\text{ cm}$ có tâm đối xứng $O$, bạn Minh gấp đôi theo trục đứng rồi gấp đôi theo trục ngang để được hình vuông nhỏ cạnh $%s\\text{ cm}$, sau đó gấp chéo tiếp một lần nữa theo đường chéo qua $O$ để được tam giác vuông $8$ lớp giấy (như hình vẽ). Bạn Minh cắt bỏ một góc tam giác vuông có hai cạnh góc vuông bằng $%s\\text{ cm}$ và $%s\\text{ cm}$ (phần tô màu) rồi mở hết tờ giấy ra. Diện tích phần giấy còn lại bằng bao nhiêu xăng-ti-mét vuông?\n%s'
        % (L, a, u, v, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    cut_1 = Decimal(u * v) / Decimal(2)
    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    loigiai = (
        'Diện tích tờ giấy hình vuông ban đầu là: $%s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Diện tích phần tam giác vuông cắt bỏ trên mỗi lớp giấy là: $\\dfrac{%s \\cdot %s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vì phần cắt nằm trên tam giác gồm $8$ lớp giấy nên tổng diện tích bị cắt bỏ là: $8 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Diện tích phần giấy còn lại sau khi mở ra là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (L, 4 * a * a, u, v, fmt(cut_1), fmt(cut_1), 4 * u * v, 4 * a * a, 4 * u * v, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
