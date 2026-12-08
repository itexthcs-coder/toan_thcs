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

def bt_dang3_p2_b3_c5_ds7(self):
    # Dạng 3: Phân tích biểu đồ đoạn thẳng kép (hai dãy tuyến tính ngược chiều)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            x0 = random.randint(30, 40)
            dx = random.randint(9, 12)
            dy = random.randint(4, 6)
            y0 = x0 + dx + dy + random.randint(2, 5)
            X = [x0 + i * dx for i in range(4)]
            Y = [y0 - i * dy for i in range(4)]
            if X[1] < Y[1] and X[2] > Y[2]:
                break

        hieu_2023 = X[2] - Y[2]
        kc_2024 = X[3] - Y[3]

        tabular = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|}\n'
            '\\hline\n'
            'Năm & $2021$ & $2022$ & $2023$ & $2024$ \\\\ \\hline\n'
            'Bộ $(X)$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            'Bộ $(Y)$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (X[0], X[1], X[2], X[3], Y[0], Y[1], Y[2], Y[3])
        )

        noidungcauhoi = (
            'Hai bộ số liệu $(X)$ và $(Y)$ được biểu diễn chung trên một biểu đồ đoạn thẳng qua $4$ năm từ $2021$ đến $2024$ với bảng thống kê tương ứng như sau:\\* %s'
            % (tabular)
        )

        da1_d = '\\True Hai đường gấp khúc biểu diễn $(X)$ và $(Y)$ cắt nhau tại một điểm nằm trong khoảng từ năm $2022$ đến năm $2023$'
        da1_s = 'Hai đường gấp khúc biểu diễn $(X)$ và $(Y)$ cắt nhau tại một điểm có hoành độ ứng với năm $2022$'
        lg1 = 'Tại năm $2022$, giá trị của $(X)$ là $%s$ nhỏ hơn $(Y)$ là $%s$; đến năm $2023$, giá trị của $(X)$ là $%s$ lớn hơn $(Y)$ là $%s$. Do đó hai đường gấp khúc cắt nhau trong khoảng giữa năm $2022$ và năm $2023$.' % (X[1], Y[1], X[2], Y[2])

        da2_d = '\\True Tại năm $2023$, giá trị của $(X)$ lớn hơn giá trị của $(Y)$ là $%s$ đơn vị' % (hieu_2023)
        da2_s = 'Tại năm $2023$, giá trị của $(X)$ lớn hơn giá trị của $(Y)$ là $%s$ đơn vị' % (hieu_2023 + 4)
        lg2 = 'Tại năm $2023$, hiệu giá trị giữa $(X)$ và $(Y)$ là $%s - %s = %s$ đơn vị.' % (X[2], Y[2], hieu_2023)

        da3_d = '\\True Độ dốc đi lên của đường $(X)$ lớn hơn độ dốc đi xuống của đường $(Y)$'
        da3_s = 'Độ dốc đi lên của đường $(X)$ nhỏ hơn độ dốc đi xuống của đường $(Y)$'
        lg3 = 'Mỗi năm $(X)$ tăng $%s$ đơn vị, trong khi $(Y)$ giảm $%s$ đơn vị. Vì $%s > %s$ nên độ dốc đi lên của đường $(X)$ lớn hơn độ dốc đi xuống của đường $(Y)$.' % (dx, dy, dx, dy)

        da4_d = '\\True Khoảng cách theo phương thẳng đứng giữa hai điểm dữ liệu của $(X)$ và $(Y)$ tại năm $2024$ bằng $%s$ đơn vị' % (kc_2024)
        da4_s = 'Khoảng cách theo phương thẳng đứng giữa hai điểm dữ liệu của $(X)$ và $(Y)$ tại năm $2024$ bằng $%s$ đơn vị' % (kc_2024 - 5)
        lg4 = 'Tại năm $2024$, khoảng cách theo phương thẳng đứng giữa hai điểm dữ liệu là $|%s - %s| = %s$ đơn vị.' % (X[3], Y[3], kc_2024)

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
