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

def bt_dang17_p3_b1_c5_hh6(self):
    # Dạng 17: Bài toán thực tế làm cổng sắt hai cánh đối xứng trục (TikZ)
    # Moi canh rong w (m), cao cot ngoai h (m), dinh mai cao hon cot -> thanh cheo dai c (m), thanh giua dung cao h_mid (m).
    # Tinh tong chi phi (nghin dong) voi gia p nghin dong/met khung sat -> <= 9999.
    w_x10 = random.choice([12, 15, 18])  # 1.2, 1.5, 1.8 m
    h_x10 = random.choice([16, 18, 20])  # 1.6, 1.8, 2.0 m
    c_x10 = random.choice([14, 15, 17])  # 1.4, 1.5, 1.7 m
    h_mid_x10 = h_x10 + 5  # 2.1, 2.3, 2.5 m
    # Moi canh khung kin co 4 canh: day w + cot ngoai h + cheo c + thanh dung o khe giua h_mid
    # Tong chieu dai 1 canh = (w + h + c + h_mid)/10; 2 canh doi xung = 2*(w+h+c+h_mid)/10 m
    tong_x10 = 2 * (w_x10 + h_x10 + c_x10 + h_mid_x10)
    # Chia cho 10, nhan voi gia 150 hoac 200 nghin/m -> chia het cho 10!
    gia = random.choice([120, 150, 200, 250])
    # tong_x10 * gia // 10 -> kiem tra <= 9999
    while (tong_x10 * gia) // 10 > 9999:
        gia = 150
    chi_phi = (tong_x10 * gia) // 10

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    w_str = fmt(Decimal(w_x10) / Decimal(10))
    h_str = fmt(Decimal(h_x10) / Decimal(10))
    c_str = fmt(Decimal(c_x10) / Decimal(10))
    hm_str = fmt(Decimal(h_mid_x10) / Decimal(10))
    mot_canh_str = fmt(Decimal(w_x10 + h_x10 + c_x10 + h_mid_x10) / Decimal(10))
    hai_canh_str = fmt(Decimal(tong_x10) / Decimal(10))
    kq_str = str(chi_phi)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1.1pt] (-2.0,0)--(0,0)--(0,2.5)--(-2.0,1.8)--cycle;\n'
        '\\draw[line width=1.1pt] (0,0)--(2.0,0)--(2.0,1.8)--(0,2.5)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (0,-0.3)--(0,2.9) node[above] {$d$};\n'
        '\\node[below] at (-1.0,0) {$%s\\text{ m}$};\n'
        '\\node[left] at (-2.0,0.9) {$%s\\text{ m}$};\n'
        '\\node[above left] at (-1.0,2.15) {$%s\\text{ m}$};\n'
        '\\node[right] at (0.05,1.2) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (w_str, h_str, c_str, hm_str)
    )

    noidungcauhoi = (
        'Một bộ cổng sắt gồm hai cánh giống hệt nhau và đối xứng qua đường thẳng đứng $d$ ở chính giữa (như hình vẽ). Biết khung viền ngoài mỗi cánh gồm cạnh đáy dài $%s\\text{ m}$, cạnh đứng bên ngoài cao $%s\\text{ m}$, cạnh chéo phía trên dài $%s\\text{ m}$ và cạnh đứng sát trục $d$ cao $%s\\text{ m}$. Nếu giá vật liệu và công làm khung viền là $%s$ nghìn đồng cho mỗi mét dài thì tổng chi phí làm khung viền cho cả hai cánh cổng hết bao nhiêu nghìn đồng?\n%s'
        % (w_str, h_str, c_str, hm_str, gia, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Độ dài khung viền của một cánh cổng là: $%s + %s + %s + %s = %s\\text{ (m)}$.\\\\'
        'Do hai cánh đối xứng nhau qua trục $d$ nên tổng độ dài khung viền cả hai cánh là: $2 \\cdot %s = %s\\text{ (m)}$.\\\\'
        'Tổng chi phí làm khung viền cho cả hai cánh cổng là: $%s \\cdot %s = %s$ (nghìn đồng).\\\\'
        'Vậy đáp án là $%s$.'
        % (w_str, h_str, c_str, hm_str, mot_canh_str, mot_canh_str, hai_canh_str, hai_canh_str, gia, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
