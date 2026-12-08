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

def bt_dang19_p2_b3_c5_ds7(self):
    # Dạng 19 (Thực tế Tài chính): Biểu đồ đoạn thẳng kép so sánh biến động giá vàng và giá bạc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2])
        g1 = 75 * k
        g2 = 78 * k
        g3 = 84 * k
        g4 = 82 * k

        b1 = 30 * k
        b2 = 33 * k
        b3 = 39 * k
        b4 = 41 * k

        tang_abs = 9 * k

        tabular = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|}\n'
            '\\hline\n'
            'Thời điểm & Quý I & Quý II & Quý III & Quý IV \\\\ \\hline\n'
            'Giá vàng & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            'Giá bạc & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (g1, g2, g3, g4, b1, b2, b3, b4)
        )

        noidungcauhoi = (
            'Biểu đồ đoạn thẳng kép theo dõi giá vàng miếng và giá bạc (tính theo một đơn vị quy đổi chuẩn) qua $4$ quý của một năm được tổng hợp trong bảng sau:\\* %s'
            % (tabular)
        )

        da1_d = '\\True Trong giai đoạn từ Quý I đến Quý III, mức tăng tuyệt đối (tính bằng đơn vị giá) của vàng và bạc là bằng nhau'
        da1_s = 'Trong giai đoạn từ Quý I đến Quý III, mức tăng tuyệt đối của giá vàng lớn hơn giá bạc'
        lg1 = 'Từ Quý I đến Quý III, giá vàng tăng $%s - %s = %s$ đơn vị; giá bạc tăng $%s - %s = %s$ đơn vị nên mức tăng tuyệt đối của hai loại là bằng nhau.' % (g3, g1, tang_abs, b3, b1, tang_abs)

        da2_d = '\\True Xét về tỉ lệ phần trăm tăng giá từ Quý I đến Quý III, giá bạc tăng nhanh hơn giá vàng'
        da2_s = 'Xét về tỉ lệ phần trăm tăng giá từ Quý I đến Quý III, giá vàng tăng nhanh hơn giá bạc'
        lg2 = 'Tỉ lệ tăng của giá bạc là $\\dfrac{%s}{%s} \\cdot 100\\%% = 30\\%%$, trong khi tỉ lệ tăng của giá vàng là $\\dfrac{%s}{%s} \\cdot 100\\%% = 12\\%%$. Do đó giá bạc tăng nhanh hơn.' % (tang_abs, b1, tang_abs, g1)

        da3_d = '\\True Tại Quý IV, hai loại kim loại quý này có xu hướng biến động ngược chiều nhau'
        da3_s = 'Tại Quý IV, cả giá vàng và giá bạc đều đồng loạt giảm so với Quý III'
        lg3 = 'Từ Quý III sang Quý IV, giá vàng giảm từ $%s$ xuống $%s$, trong khi giá bạc tiếp tục tăng từ $%s$ lên $%s$ (biến động ngược chiều nhau).' % (g3, g4, b3, b4)

        da4_d = '\\True Trên biểu đồ đoạn thẳng kép, đường biểu diễn giá vàng luôn nằm phía trên đường biểu diễn giá bạc trong cả $4$ quý'
        da4_s = 'Trên biểu đồ đoạn thẳng kép, đường biểu diễn giá bạc cắt và vượt lên trên đường biểu diễn giá vàng tại Quý IV'
        lg4 = 'Tại cả $4$ quý, giá vàng ($%s; %s; %s; %s$) đều lớn hơn giá bạc ($%s; %s; %s; %s$) nên đường biểu diễn giá vàng luôn nằm phía trên.' % (g1, g2, g3, g4, b1, b2, b3, b4)

        def count_true(ans):
            return sum('\\True' in x for x in ans)

        while True:
            c1 = random.choice([da1_d, da1_s])
            c2 = random.choice([da2_d, da2_s])
            c3 = random.choice([da3_d, da3_s])
            c4 = random.choice([da4_d, da4_s])
            if 1 <= count_true([c1, c2, c3, c4]) <= 3:
                break

        comb = list(zip([c1, c2, c3, c4], [lg1, lg2, lg3, lg4]))
        random.shuffle(comb)
        ans_s, sol_s = zip(*comb)

        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn\n'
            '{' + str(ans_s[0]) + '}\n'
            '{' + str(ans_s[1]) + '}\n'
            '{' + str(ans_s[2]) + '}\n'
            '{' + str(ans_s[3]) + '}\n'
            '\\loigiai{\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item ' + str(sol_s[0]) + '\n'
            '\\item ' + str(sol_s[1]) + '\n'
            '\\item ' + str(sol_s[2]) + '\n'
            '\\item ' + str(sol_s[3]) + '\n'
            '\\end{enumEX}}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
