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

def bt_dang12_p3_b2_c10_hh8(self):
    # Dạng 12: Hình chóp tứ giác đều nội tiếp trong hình lập phương
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([6, 8, 10, 12, 14, 16])
        nua_a = a // 2
        # Cạnh bên OA^2 = a^2 + (a*sqrt(2)/2)^2 = a^2 + a^2/2 = 3*a^2/2
        canh_ben_binh = (3 * (a**2)) // 2
        val = 4 * math.sqrt(canh_ben_binh)
        number = Decimal(str(val))
        kq = number.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')

        noidungcauhoi = ('''Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng $%s\\text{ cm}$. Gọi $O$ là giao điểm hai đường chéo của mặt đáy $A'B'C'D'$. Xét hình chóp tứ giác đều $O.ABCD$, tính tổng độ dài tất cả các cạnh bên của hình chóp $O.ABCD$ (kết quả làm tròn đến hàng phần mười, đơn vị: $\\text{cm}$).'''
                         % (a))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Gọi $I$ là giao điểm hai đường chéo của hình vuông $ABCD$, khi đó $OI = %s\\text{ cm}$ là đường cao của hình chóp tứ giác đều $O.ABCD$.\\
Độ dài đường chéo đáy $AC = %s\\sqrt{2}\\text{ cm}$, suy ra $IA = \\dfrac{AC}{2} = %s\\sqrt{2}\\text{ (cm)}$.\\
Áp dụng định lí Pythagore cho tam giác $OIA$ vuông tại $I$, ta có:\\
$OA^2 = OI^2 + IA^2 = %s^2 + (%s\\sqrt{2})^2 = %s + %s = %s$, suy ra $OA = \\sqrt{%s}\\text{ (cm)}$.\\
Tổng độ dài bốn cạnh bên của hình chóp $O.ABCD$ là:\\
$4 \\cdot OA = 4\\sqrt{%s} \\approx %s\\text{ (cm)}$.'''
                   % (a, a, nua_a, a, nua_a, a**2, 2*(nua_a**2), canh_ben_binh, canh_ben_binh, canh_ben_binh, kq_str))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
