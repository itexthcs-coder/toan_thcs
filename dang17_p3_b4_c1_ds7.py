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

def bt_dang17_p3_b4_c1_ds7(self):
    # Dạng 17: Bài toán thực tế sự thay đổi nhiệt độ kèm hình vẽ TikZ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            t_sang_dec = random.choice([-25, -18, -15, -12, 12, 15])
            tang_dec = random.choice([45, 52, 58, 64, 75])
            giam_dec = random.choice([55, 62, 67, 78, 85])
            t_trua = Rational(t_sang_dec + tang_dec, 10)
            t_toi = t_trua - Rational(giam_dec, 10)
            dec_kq = Decimal(t_toi.p) / Decimal(t_toi.q)
            if len(str(dec_kq).replace('.', ',')) <= 4 and -999 < float(t_toi) < 9999:
                break
        
        sang_str = str(Decimal(t_sang_dec)/Decimal(10)).replace('.', ',')
        tang_str = str(Decimal(tang_dec)/Decimal(10)).replace('.', ',')
        giam_str = str(Decimal(giam_dec)/Decimal(10)).replace('.', ',')
        trua_str = str(Decimal(t_trua.p)/Decimal(t_trua.q)).replace('.', ',')
        kq_str = str(dec_kq).replace('.', ',')
        
        noidungcauhoi = ('''Vào lúc $6$ giờ sáng tại đỉnh Mẫu Sơn (Lạng Sơn), nhiệt độ đo được là $%s^\\circ\\text{C}$. Đến $12$ giờ trưa, nhiệt độ tăng thêm $%s^\\circ\\text{C}$. Đến $21$ giờ tối cùng ngày, nhiệt độ lại giảm đi $%s^\\circ\\text{C}$ so với lúc trưa.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (4,0);
\\coordinate (C) at (8,0);
\\draw[line width=1pt, ->] (A) -- (B) node[midway, above] {$+%s^\\circ\\text{C}$};
\\draw[line width=1pt, ->] (B) -- (C) node[midway, above] {$-%s^\\circ\\text{C}$};
\\fill (A) circle (1pt) node[below] {$6\\text{h}$ ($%s^\\circ\\text{C}$)};
\\fill (B) circle (1pt) node[below] {$12\\text{h}$};
\\fill (C) circle (1pt) node[below] {$21\\text{h}$ ($?^\\circ\\text{C}$)};
\\end{tikzpicture}
\\end{center}
Nhiệt độ lúc $21$ giờ tối hôm đó là bao nhiêu độ C?'''
                         % (sang_str, tang_str, giam_str, tang_str, giam_str, sang_str))
        
        loigiai = ('''Nhiệt độ lúc $12$ giờ trưa là:\\\\
$%s + %s = %s$ ($^\\circ\\text{C}$).\\\\
Nhiệt độ lúc $21$ giờ tối hôm đó là:\\\\
$%s - %s = %s$ ($^\\circ\\text{C}$).'''
                   % (sang_str, tang_str, trua_str,
                      trua_str, giam_str, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
