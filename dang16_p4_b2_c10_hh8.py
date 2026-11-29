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

# Dạng 16 (Thực tế): Tính diện tích giấy lụa làm chiếc đèn lồng trang trí dạng tháp
def bt_dang16_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Bộ ba Pythagore cho (d, half_a, b) = (k*u, k*v, k*w)
        bo_ba = [(12, 5, 13), (24, 10, 26), (15, 8, 17), (8, 6, 10), (24, 7, 25)]
        d, half_a, b = random.choice(bo_ba)
        a = 2 * half_a
        h_than = random.choice([20, 25, 30, 35])
        
        S_day_duoi = a * a
        S_xq_than = 4 * a * h_than
        p = 2 * a
        S_xq_chop = p * d
        S_tong = S_day_duoi + S_xq_than + S_xq_chop
        
        noidungcauhoi = ('''Trong dịp lễ hội, một xưởng thủ công làm các chiếc đèn lồng trang trí gồm phần thân dưới là một hình lăng trụ đứng đáy vuông cạnh $%s\\text{ cm}$, cao $%s\\text{ cm}$ và phần chóp mái phía trên là một hình chóp tứ giác đều có cùng đáy với thân đèn, độ dài cạnh bên của phần chóp là $%s\\text{ cm}$ (không có vách ngăn giữa phần thân và phần chóp). Xưởng cần dùng giấy lụa để bọc kín toàn bộ mặt xung quanh của thân đèn, mặt xung quanh của phần chóp mái và mặt đáy dưới cùng. Tính diện tích giấy lụa cần dùng cho mỗi chiếc đèn (coi các mép dán không đáng kể).
\\begin{center}
\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.4,-1.2);
\\coordinate (C) at (2.6,-1.2);
\\coordinate (D) at (4.0,0);
\\coordinate (A1) at (0,2.2);
\\coordinate (B1) at (-1.4,1.0);
\\coordinate (C1) at (2.6,1.0);
\\coordinate (D1) at (4.0,2.2);
\\coordinate (O1) at ($(A1)!0.5!(C1)$);
\\coordinate (S) at ($(O1)+(0,2.6)$);
\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(C1)--(B1)--cycle (C)--(C1) (S)--(B1) (S)--(C1) (S)--(D1);
\\draw[line width=1pt, dashed] (B)--(A)--(D) (A)--(A1) (B1)--(A1)--(D1) (S)--(A1) (S)--(O1) (A1)--(C1) (B1)--(D1);
\\fill (A) circle (1pt);
\\fill (B) circle (1pt);
\\fill (C) circle (1pt);
\\fill (D) circle (1pt);
\\fill (A1) circle (1pt);
\\fill (B1) circle (1pt);
\\fill (C1) circle (1pt);
\\fill (D1) circle (1pt);
\\fill (S) circle (1pt) node[above] {$S$};
\\end{tikzpicture}
\\end{center}'''
                         % (a, h_than, b))
        
        loigiai = ('''Ta phân tích cấu tạo bề mặt cần bọc giấy lụa của chiếc đèn lồng thành ba phần:\\
1. \\textbf{Phần mặt đáy dưới cùng} (hình vuông cạnh $%s\\text{ cm}$):\\
$S_{\\text{đáy}} = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
2. \\textbf{Phần mặt xung quanh của thân đèn} (hình hộp chữ nhật có đáy vuông cạnh $%s\\text{ cm}$, cao $%s\\text{ cm}$):\\
$S_{xq\\text{ thân}} = 4 \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
3. \\textbf{Phần mặt xung quanh của chóp mái} (hình chóp tứ giác đều có cạnh đáy $%s\\text{ cm}$, cạnh bên $%s\\text{ cm}$):\\
- Gọi $d$ là độ dài trung đoạn của phần chóp mái. Vì mỗi mặt bên là tam giác cân có cạnh bên $%s\\text{ cm}$ và cạnh đáy $%s\\text{ cm}$ nên nửa cạnh đáy là $\\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Áp dụng định lí Pythagore, độ dài trung đoạn của phần chóp mái là:\\
$d = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\text{ (cm)}$.\\
- Nửa chu vi đáy của phần chóp là $p = \\dfrac{4 \\cdot %s}{2} = %s\\text{ (cm)}$.\\
- Diện tích xung quanh của phần chóp mái là:\\
$S_{xq\\text{ chóp}} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\
\\textbf{Tổng diện tích giấy lụa cần dùng} cho mỗi chiếc đèn là:\\
$S = S_{\\text{đáy}} + S_{xq\\text{ thân}} + S_{xq\\text{ chóp}} = %s + %s + %s = %s\\text{ (cm}^2\\text{)}$.\\
Vậy diện tích giấy lụa cần dùng cho mỗi chiếc đèn là $%s\\text{ cm}^2$.'''
                   % (a, a, S_day_duoi, a, h_than, a, h_than, S_xq_than, a, b, b, a, a, half_a, b, half_a, b**2, half_a**2, d**2, d, a, p, p, d, S_xq_chop, S_day_duoi, S_xq_than, S_xq_chop, S_tong, S_tong))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
