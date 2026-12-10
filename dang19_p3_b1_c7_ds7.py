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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang19_p3_b1_c7_ds7(self):
    # Dạng 19: Bài toán diện tích thực tế (làm lối đi bao quanh khu vườn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            dai = randint(24, 45)
            rong = randint(16, 28)
            if dai <= rong:
                continue
            x_rong = Decimal(choice([10, 15, 20, 25])) / Decimal(10)
            dai_con = Decimal(dai) - Decimal(2) * x_rong
            rong_con = Decimal(rong) - Decimal(2) * x_rong
            dien_tich = dai_con * rong_con
            if dien_tich == int(dien_tich):
                kq_str = str(int(dien_tich))
            else:
                kq_str = str(dien_tich.quantize(Decimal('0.1'))).replace('.', ',')
            if len(kq_str) <= 4 and -999 < float(dien_tich) < 9999:
                break

        str_x = str(int(x_rong)) if x_rong == int(x_rong) else str(x_rong).replace('.', ',')
        str_d_con = str(int(dai_con)) if dai_con == int(dai_con) else str(dai_con).replace('.', ',')
        str_r_con = str(int(rong_con)) if rong_con == int(rong_con) else str(rong_con).replace('.', ',')

        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (5,0);
\\coordinate (C) at (5,3.2);
\\coordinate (D) at (0,3.2);
\\coordinate (E) at (0.6,0.6);
\\coordinate (F) at (4.4,0.6);
\\coordinate (G) at (4.4,2.6);
\\coordinate (H) at (0.6,2.6);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
\\draw[line width=1pt] (E)--(F)--(G)--(H)--cycle;
\\draw[line width=1pt, <->] (0,1.6)--(0.6,1.6) node[midway, above] {$x$};
\\draw[line width=1pt, <->] (2.5,0)--(2.5,0.6) node[midway, right] {$x$};
\\node[below] at (2.5,0) {$%s$ m};
\\node[right] at (5,1.6) {$%s$ m};
\\node at (2.5,1.6) {Đất trồng hoa};
\\end{tikzpicture}
\\end{center}''' % (dai, rong))

        noidungcauhoi = ('''Một mảnh vườn hình chữ nhật có chiều dài $%s$ m và chiều rộng $%s$ m. Người ta làm một lối đi rộng $x$ m ($0 < x < 8$) chạy xung quanh sát mép bên trong mảnh vườn, phần đất còn lại ở giữa dùng để trồng hoa (như hình vẽ). Tính diện tích phần đất trồng hoa (đơn vị: $\\text{m}^2$) khi bề rộng lối đi $x = %s$ m.%s'''
                         % (dai, rong, str_x, hinh_ve))

        loigiai = ('''Do lối đi bao quanh cả bốn phía nên phần đất trồng hoa ở giữa là hình chữ nhật có chiều dài $(%s - 2x)$ m và chiều rộng $(%s - 2x)$ m.\\\\
Biểu thức biểu thị diện tích phần đất trồng hoa là: $S = (%s - 2x)(%s - 2x)$ ($\\text{m}^2$).\\\\
Thay $x = %s$ vào biểu thức $S$, ta được:\\\\
$S = (%s - 2 \\cdot %s)(%s - 2 \\cdot %s) = %s \\cdot %s = %s$ ($\\text{m}^2$).'''
                   % (dai, rong, dai, rong,
                      str_x, dai, str_x, rong, str_x, str_d_con, str_r_con, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
