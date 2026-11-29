# -*- coding: utf-8 -*-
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

# Dạng 9: Tính diện tích toàn bộ các mặt của khối hộp chữ nhật bị khoét rỗng hình chóp
def bt_dang9_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ba = [(15, 8, 17), (12, 5, 13), (8, 6, 10), (24, 7, 25)]
        h_0, half_a_0, d_0 = random.choice(bo_ba)
        h = h_0
        half_a = half_a_0
        a = 2 * half_a
        d = d_0
        
        S_day_tren = a * a
        S_xq_hop = 4 * a * h
        p = 2 * a
        S_xq_chop = p * d
        S_tong = S_day_tren + S_xq_hop + S_xq_chop
        
        noidungcauhoi = ('''Một khối hình hộp chữ nhật $ABCD.A'B'C'D'$ có đáy $ABCD$ là hình vuông cạnh $%s\\text{ cm}$ và chiều cao $AA' = %s\\text{ cm}$. Người ta khoét bỏ phần bên trong có dạng một hình chóp tứ giác đều $O.ABCD$ với đỉnh $O$ là tâm của mặt đáy trên $A'B'C'D'$. Tính tổng diện tích toàn bộ các mặt (gồm các mặt bên ngoài và các mặt vát bên trong) của phần khối còn lại.
\\begin{center}
\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.4,-1.2);
\\coordinate (C) at (2.6,-1.2);
\\coordinate (D) at (4.0,0);
\\coordinate (A1) at (0,3.2);
\\coordinate (B1) at (-1.4,2.0);
\\coordinate (C1) at (2.6,2.0);
\\coordinate (D1) at (4.0,3.2);
\\coordinate (O) at ($(A1)!0.5!(C1)$);
\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(C1)--(B1)--cycle (B1)--(A1)--(D1) (C)--(C1);
\\draw[line width=1pt, dashed] (B)--(A)--(D) (A)--(A1) (O)--(A) (O)--(B) (O)--(C) (O)--(D) (A1)--(C1) (B1)--(D1);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[below right] {$C$};
\\fill (D) circle (1pt) node[right] {$D$};
\\fill (A1) circle (1pt) node[above left] {$A'$};
\\fill (B1) circle (1pt) node[left] {$B'$};
\\fill (C1) circle (1pt) node[right] {$C'$};
\\fill (D1) circle (1pt) node[above right] {$D'$};
\\fill (O) circle (1pt) node[above] {$O$};
\\end{tikzpicture}
\\end{center}'''
                         % (a, h))
        
        loigiai = ('''Khi khoét bỏ hình chóp tứ giác đều $O.ABCD$ từ khối hộp chữ nhật $ABCD.A'B'C'D'$, mặt đáy dưới $ABCD$ bị mất đi, thay vào đó là $4$ mặt bên của hình chóp $O.ABCD$ tạo thành phần bề mặt vát bên trong.\\
- Diện tích mặt đáy trên $A'B'C'D'$ là:\\
$S_{\\text{đáy trên}} = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Diện tích bốn mặt xung quanh bên ngoài của hình hộp chữ nhật là:\\
$S_{xq\\text{ hộp}} = 4 \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
- Hình chóp tứ giác đều $O.ABCD$ có cạnh đáy $a = %s\\text{ cm}$ và chiều cao bằng chiều cao hình hộp $h = %s\\text{ cm}$. Gọi $I$ là tâm đáy $ABCD$ và $H$ là trung điểm $CD$, ta có $OI = %s\\text{ cm}$ và $IH = \\dfrac{%s}{2} = %s\\text{ cm}$.\\
- Áp dụng định lí Pythagore cho tam giác vuông $OIH$, trung đoạn $d = OH$ của hình chóp là:\\
$d = \\sqrt{OI^2 + IH^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s} = %s\\text{ (cm)}$.\\
- Nửa chu vi đáy $ABCD$ là $p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (cm)}$.\\
- Diện tích bốn mặt vát bên trong (diện tích xung quanh của hình chóp $O.ABCD$) là:\\
$S_{xq\\text{ chóp}} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
- Tổng diện tích toàn bộ các mặt của phần khối còn lại là:\\
$S = S_{\\text{đáy trên}} + S_{xq\\text{ hộp}} + S_{xq\\text{ chóp}} = %s + %s + %s = %s\\text{ (cm}^2\\text{)}$.\\
Vậy tổng diện tích toàn bộ các mặt của phần khối còn lại là $%s\\text{ cm}^2$.'''
                   % (a, S_day_tren, a, h, S_xq_hop, a, h, h, a, half_a, h, half_a, d**2, d, a, p, p, d, S_xq_chop, S_day_tren, S_xq_hop, S_xq_chop, S_tong, S_tong))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
