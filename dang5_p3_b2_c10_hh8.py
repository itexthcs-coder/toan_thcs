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

from sympy.abc import x, y, z, t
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
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang5_p3_b2_c10_hh8(self):
    # Dạng 5: Gấp hình chóp tứ giác đều từ miếng bìa hình vuông lớn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([6, 8, 10, 12, 14])
        d = random.choice([5, 6, 7, 8, 9, 10])
        a_lon = a + 2 * d
        sxq = 2 * a * d
        kq_str = str(sxq)

        noidungcauhoi = ('''Từ một miếng bìa hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$, người ta cắt bỏ bốn tam giác cân bằng nhau ở bốn góc để giữ lại phần bìa gồm một hình vuông ở chính giữa có cạnh bằng $%s\\text{ cm}$ và bốn tam giác cân gắn vào bốn cạnh của hình vuông đó (đỉnh của bốn tam giác cân nằm trên trung điểm bốn cạnh của hình vuông $ABCD$). Gấp phần bìa còn lại theo các cạnh của hình vuông nhỏ để được một hình chóp tứ giác đều. Tính diện tích xung quanh của hình chóp tạo thành (đơn vị: $\\text{cm}^2$).'''
                         % (a_lon, a))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Đại lượng} & \\textbf{Giá trị} \\\\
\\hline
Cạnh hình vuông ban đầu & $%s\\text{ cm}$ \\\\
\\hline
Cạnh đáy hình chóp tạo thành & $%s\\text{ cm}$ \\\\
\\hline
Trung đoạn hình chóp & $%s\\text{ cm}$ \\\\
\\hline
\\end{tabular}
\\end{center}
Khi gấp miếng bìa thành hình chóp tứ giác đều, mặt đáy là hình vuông cạnh $a = %s\\text{ cm}$.\\\\
Chiều cao của mỗi tam giác mặt bên (trung đoạn $d$) chính là khoảng cách từ cạnh hình vuông nhỏ ở giữa đến cạnh hình vuông ban đầu:\\\\
$d = \\dfrac{%s - %s}{2} = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình chóp tứ giác đều tạo thành là:\\\\
$S_{xq} = p \\cdot d = \\dfrac{4 \\cdot %s}{2} \\cdot %s = %s\\text{ (cm}^2\\text{)}$.'''
                   % (a_lon, a, d, a, a_lon, a, d, a, d, sxq))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
