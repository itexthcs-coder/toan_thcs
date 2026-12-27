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

def bt_dang13_p3_b1_c5_hh6(self):
    # Dạng 13: Khoảng cách điểm qua hai phép đối xứng trục liên tiếp trên hai đường thẳng song song (TikZ)
    k = random.choice([3, 4, 5])
    a_x2 = random.choice([3, 5])  # a = 1.5 hoac 2.5 (luon < k)
    a_dec = Decimal(a_x2) / Decimal(2)
    dist_m2_d1 = Decimal(2 * k) - a_dec

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    a_str = fmt(a_dec)
    k_minus_a = fmt(Decimal(k) - a_dec)
    kq_str = fmt(dist_m2_d1)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, dashed] (1.6,-0.5)--(1.6,1.8) node[above] {$d_1$};\n'
        '\\draw[line width=1pt, dashed] (4.2,-0.5)--(4.2,1.8) node[above] {$d_2$};\n'
        '\\coordinate (M) at (0.4,0.7);\n'
        '\\coordinate (M1) at (2.8,0.7);\n'
        '\\coordinate (M2) at (5.6,0.7);\n'
        '\\draw[line width=0.8pt] (M)--(M2);\n'
        '\\fill (M) circle (1.4pt) node[above] {$M$};\n'
        '\\fill (M1) circle (1.4pt) node[above] {$M_1$};\n'
        '\\fill (M2) circle (1.4pt) node[above] {$M_2$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai đường thẳng song song $d_1 // d_2$ nằm cách nhau một khoảng bằng $%s\\text{ cm}$ ($d_1$ nằm bên trái $d_2$). Lấy điểm $M$ nằm bên trái đường thẳng $d_1$ và cách $d_1$ một đoạn bằng $%s\\text{ cm}$. Khi gấp mặt phẳng theo $d_1$, điểm $M$ chồng khít lên điểm $M_1$; tiếp tục gấp mặt phẳng theo $d_2$, điểm $M_1$ chồng khít lên điểm $M_2$ (như hình vẽ). Điểm $M_2$ nằm cách đường thẳng $d_1$ bao nhiêu xăng-ti-mét?\n%s'
        % (k, a_str, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Vì khi gấp theo $d_1$, điểm $M$ chồng khít lên $M_1$ nên $M_1$ nằm bên phải $d_1$ và cách $d_1$ một đoạn bằng $%s\\text{ cm}$.\\\\'
        'Do $d_1$ và $d_2$ cách nhau $%s\\text{ cm}$ ($%s < %s$) nên $M_1$ nằm giữa $d_1$ và $d_2$, cách $d_2$ một khoảng là: $%s - %s = %s\\text{ (cm)}$.\\\\'
        'Khi gấp theo $d_2$, $M_1$ chồng khít lên $M_2$ nên $M_2$ nằm bên phải $d_2$ và cách $d_2$ đúng $%s\\text{ cm}$.\\\\'
        'Vậy khoảng cách từ $M_2$ đến đường thẳng $d_1$ là: $%s + %s = %s\\text{ (cm)}$.\\\\'
        'Đáp án là $%s$.'
        % (a_str, k, a_str, k, k, a_str, k_minus_a, k_minus_a, k, k_minus_a, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
