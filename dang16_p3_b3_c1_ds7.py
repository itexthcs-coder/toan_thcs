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

def bt_dang16_p3_b3_c1_ds7(self):
    # Dạng 16: Bài toán ứng dụng Sinh học - Sự nhân đôi tế bào vi khuẩn (có hình vẽ TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        n0 = random.choice([3, 5, 7, 10, 15])
        chu_ki, gio, so_lan = random.choice([
            (20, 3, 9),
            (30, 4, 8),
            (15, 2, 8),
            (20, 2, 6),
            (30, 5, 10)
        ])
        tong_phut = gio * 60
        ans = n0 * (2 ** so_lan)
        
        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A0) at (0,0);
\\coordinate (B1) at (2.2,0.8);
\\coordinate (B2) at (2.2,-0.8);
\\coordinate (C1) at (4.4,1.2);
\\coordinate (C2) at (4.4,0.4);
\\coordinate (C3) at (4.4,-0.4);
\\coordinate (C4) at (4.4,-1.2);
\\draw[line width=1pt, ->] (A0)--(B1);
\\draw[line width=1pt, ->] (A0)--(B2);
\\draw[line width=1pt, ->] (B1)--(C1);
\\draw[line width=1pt, ->] (B1)--(C2);
\\draw[line width=1pt, ->] (B2)--(C3);
\\draw[line width=1pt, ->] (B2)--(C4);
\\fill (A0) circle (2pt) node[left] {Ban đầu ($1$)};
\\fill (B1) circle (2pt);
\\fill (B2) circle (2pt);
\\fill (C1) circle (2pt);
\\fill (C2) circle (2pt);
\\fill (C3) circle (2pt);
\\fill (C4) circle (2pt);
\\node[above] at (2.2,1.1) {Lần $1$ ($2^1$)};
\\node[above] at (4.4,1.4) {Lần $2$ ($2^2$)};
\\end{tikzpicture}
\\end{center}''')
        
        noidungcauhoi = ('''Một loại vi khuẩn trong điều kiện nuôi cấy thích hợp cứ sau $%s$ phút lại phân đôi một lần (minh họa như sơ đồ dưới đây). Ban đầu trong bình nuôi cấy có $%s$ tế bào vi khuẩn. Hỏi sau $%s$ giờ, số lượng tế bào vi khuẩn trong bình là bao nhiêu?\\\\
%s'''
                         % (chu_ki, n0, gio, hinh_ve))
        
        dapan = '\n\\shortans[0]{$%s$}\n' % (str(ans))
        
        loigiai = ('''Đổi $%s$ giờ $= %s \\cdot 60 = %s$ phút.\\\\
Số lần phân đôi của vi khuẩn sau $%s$ giờ là: $%s : %s = %s$ (lần).\\\\
Cứ mỗi lần phân đôi, số tế bào lại gấp lên $2$ lần nên sau $%s$ lần phân đôi, mỗi tế bào ban đầu tạo thành $2^{%s}$ tế bào.\\\\
Vậy sau $%s$ giờ, tổng số tế bào vi khuẩn thu được là:\\\\
$%s \\cdot 2^{%s} = %s \\cdot %s = %s$ (tế bào).'''
                   % (gio, gio, tong_phut,
                      gio, tong_phut, chu_ki, so_lan,
                      so_lan, so_lan,
                      gio,
                      n0, so_lan, n0, 2 ** so_lan, ans))
                   
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
