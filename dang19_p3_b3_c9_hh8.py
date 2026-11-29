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

def bt_dang19_p3_b3_c9_hh8(self):
    # Dạng 19: Bài toán thực tế - Khoảng cách hai phương tiện chuyển động theo hai hướng vuông góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_ba = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (6, 8, 10), (9, 12, 15)]
        v1_0, v2_0, v_tong_0 = random.choice(bo_ba)
        k_v = randint(2, 4)
        v1 = k_v * v1_0
        v2 = k_v * v2_0
        thoi_gian_opt = [
            (Rational(3, 2), '1~\\text{giờ}~30~\\text{phút}', '1,5'),
            (Rational(2, 1), '2~\\text{giờ}', '2'),
            (Rational(5, 2), '2~\\text{giờ}~30~\\text{phút}', '2,5')
        ]
        t_val, t_text, t_dec = random.choice(thoi_gian_opt)
        s1 = int(v1 * t_val)
        s2 = int(v2 * t_val)
        kc = int(k_v * v_tong_0 * t_val)
        s1_sq = s1 ** 2
        s2_sq = s2 ** 2
        kc_sq = kc ** 2
        kq_str = str(kc)

        noidungcauhoi = ('''Hai tàu đánh cá cùng xuất phát từ một bến cảng $O$. Tàu thứ nhất chạy thẳng về hướng Đông với vận tốc $%s~\\text{km/h}$, tàu thứ hai chạy thẳng về hướng Bắc với vận tốc $%s~\\text{km/h}$. Hỏi sau $%s$, khoảng cách đường chim bay giữa hai tàu là bao nhiêu kilômét?\\
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\coordinate (O) at (0,0);
        \\coordinate (A) at (3.2,0);
        \\coordinate (B) at (0,2.4);
        \\draw[line width=1pt] (O)--(A)--(B)--cycle;
        \\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);
        \\fill (O) circle (1pt) node[below left] {$O$};
        \\fill (A) circle (1pt) node[below right] {$A$};
        \\fill (B) circle (1pt) node[above left] {$B$};
        \\end{tikzpicture}
        \\end{center}''' % (v1, v2, t_text))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Đổi $%s = %s~(\\text{giờ})$.\\
        Gọi $A$ và $B$ lần lượt là vị trí của tàu thứ nhất (đi về hướng Đông) và tàu thứ hai (đi về hướng Bắc) sau $%s~\\text{giờ}$.\\
        Vì hướng Đông và hướng Bắc vuông góc với nhau nên tam giác $OAB$ vuông tại $O$.\\
        \\begin{center}
        \\begin{tabular}{|c|c|c|c|}
        \\hline
        Đối tượng & Vận tốc ($\\text{km/h}$) & Thời gian ($\\text{giờ}$) & Quãng đường ($\\text{km}$) \\\\
        \\hline
        Tàu thứ nhất (hướng Đông) & $%s$ & $%s$ & $OA = %s$ \\\\
        \\hline
        Tàu thứ hai (hướng Bắc) & $%s$ & $%s$ & $OB = %s$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}
        Áp dụng định lí Pythagore cho tam giác $OAB$ vuông tại $O$, ta có:\\
        $AB^2 = OA^2 + OB^2 = %s^2 + %s^2 = %s + %s = %s$.\\
        Vậy khoảng cách đường chim bay giữa hai tàu sau $%s$ là $AB = \\sqrt{%s} = %s~(\\text{km})$.'''
                   % (t_text, t_dec,
                      t_dec,
                      v1, t_dec, s1,
                      v2, t_dec, s2,
                      s1, s2, s1_sq, s2_sq, kc_sq,
                      t_text, kc_sq, kc))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
