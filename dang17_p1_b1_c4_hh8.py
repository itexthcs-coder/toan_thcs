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


def bt_dang17_p1_b1_c4_hh8(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.randint(2, 4)
        b = random.randint(a + 1, 6)
        while math.gcd(a, b) != 1:
            b = random.randint(a + 1, 6)
        k1 = random.randint(2, 4)
        k2 = random.randint(3, 5)
        while k1 == k2:
            k2 = random.randint(3, 5)
        qm = a * k1
        mh = b * k1
        qe = a * k2
        ek = b * k2
        kf = ek
        fh = kf + 2
        ts_em = Rational(a, b)

        # Các đáp án trắc nghiệm
        du = ['$EM // HK$ và $MF$ không song song với $KQ$']
        da = random.choice(du)
        s = ['$EM // HK$ và $MF // KQ$',
             '$EM$ không song song với $HK$ và $MF // KQ$',
             '$EM$ không song song với $HK$ và $MF$ không song song với $KQ$']
        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        # Câu hỏi
        noidungcauhoi = ('''Quan sát hình vẽ bên dưới, khẳng định nào sau đây là đúng về các cặp đường thẳng song song?
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (K) at (0,0);
\\coordinate (Q) at (5,0);
\\coordinate (H) at (1.2,3);
\\coordinate (F) at ($(H)!0.48!(K)$);
\\coordinate (M) at ($(H)!0.6!(Q)$);
\\coordinate (E) at ($(K)!0.6!(Q)$);
\\draw[line width=1pt] (H)--(K)--(Q)--cycle (E)--(M);
\\draw[line width=1pt, dashed] (F)--(M);
\\fill (H) circle (1pt) node[above] {$H$};
\\fill (K) circle (1pt) node[below left] {$K$};
\\fill (Q) circle (1pt) node[below right] {$Q$};
\\fill (F) circle (1pt) node[left] {$F$};
\\fill (M) circle (1pt) node[above right] {$M$};
\\fill (E) circle (1pt) node[below] {$E$};
\\path (H)--(F) node[midway, left] {$%s$};
\\path (F)--(K) node[midway, left] {$%s$};
\\path (H)--(M) node[midway, above right] {$%s$};
\\path (M)--(Q) node[midway, above right] {$%s$};
\\path (K)--(E) node[midway, below] {$%s$};
\\path (E)--(Q) node[midway, below] {$%s$};
\\end{tikzpicture}
\\end{center}'''
                         % (fh, kf, mh, qm, ek, qe))

        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        # Đưa các đáp án vào 1 danh sách chọn ngẫu nhiên
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        # Nội dung lời giải
        loigiai = ('''Xét $\\Delta QHK$, ta có:\\
$\\dfrac{QM}{MH} = \\dfrac{%s}{%s} = %s$ và $\\dfrac{QE}{EK} = \\dfrac{%s}{%s} = %s$.\\\\
Vì $\\dfrac{QM}{MH} = \\dfrac{QE}{EK} = %s$ nên $EM // HK$ (theo định lí Thalès đảo).\\\\
Mặt khác, xét $\\Delta HKQ$ có $\\dfrac{HF}{FK} = \\dfrac{%s}{%s} = %s$ và $\\dfrac{HM}{MQ} = \\dfrac{%s}{%s} = %s$.\\\\
Vì $\\dfrac{HF}{FK} \\neq \\dfrac{HM}{MQ}$ nên $MF$ không song song với $KQ$.\\\\
Vậy $EM // HK$ và $MF$ không song song với $KQ$.'''
                   % (qm, mh, latex(ts_em), qe, ek, latex(ts_em), latex(ts_em),
                      fh, kf, latex(Rational(fh, kf)), mh, qm, latex(Rational(mh, qm))))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
