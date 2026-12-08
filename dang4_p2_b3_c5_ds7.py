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

def bt_dang4_p2_b3_c5_ds7(self):
    # Dạng 4: Ảnh hưởng của cách chọn gốc tọa độ và đơn vị chia trên trục đứng đến độ dốc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        base = random.choice([200, 300, 400])
        m1 = base + random.randint(2, 5)
        m2 = m1 + random.randint(2, 4)
        m3 = m2 + random.randint(2, 4)
        m4 = m3 + random.randint(2, 4)
        m5 = m4 + random.randint(3, 5)
        bien_thien = m5 - m1
        kc_cm = Decimal(str(bien_thien)) / Decimal('5')
        kc_str = str(kc_cm).replace('.', ',')
        kc_sai = str(kc_cm + Decimal('1')).replace('.', ',')

        tabular = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Mốc thời gian ($t$) & $1$ & $2$ & $3$ & $4$ & $5$ \\\\ \\hline\n'
            'Giá trị ($M$) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (m1, m2, m3, m4, m5)
        )

        noidungcauhoi = (
            'Xét bảng số liệu sau:\\* %s\\* Bạn An vẽ hai biểu đồ đoạn thẳng (Biểu đồ $1$ và Biểu đồ $2$) cho cùng bảng số liệu trên với khoảng cách các mốc trên trục ngang giống hệt nhau. Ở Biểu đồ $1$, trục đứng bắt đầu từ $0$, mỗi $1\\text{ cm}$ ứng với $50$ đơn vị. Ở Biểu đồ $2$, trục đứng bắt đầu từ $%s$, mỗi $1\\text{ cm}$ ứng với $5$ đơn vị.'
            % (tabular, base)
        )

        da1_d = '\\True Trên Biểu đồ $1$, đoạn gấp khúc nối các điểm gần như nằm ngang, khó quan sát sự thay đổi của $M$'
        da1_s = 'Trên Biểu đồ $1$, đoạn gấp khúc nối các điểm rất dốc, làm nổi bật sự thay đổi của $M$'
        lg1 = 'Trên Biểu đồ $1$, độ chênh lệch từ $%s$ đến $%s$ là $%s$ đơn vị chỉ tương ứng với $\\dfrac{%s}{50} = %s\\text{ cm}$ trên giấy vẽ nên đường gấp khúc gần như nằm ngang, khó quan sát.' % (m1, m5, bien_thien, bien_thien, str(Decimal(str(bien_thien))/Decimal('50')).replace('.', ','))

        da2_d = '\\True Trên Biểu đồ $2$, khoảng cách theo chiều thẳng đứng từ điểm thấp nhất đến điểm cao nhất là $%s\\text{ cm}$' % (kc_str)
        da2_s = 'Trên Biểu đồ $2$, khoảng cách theo chiều thẳng đứng từ điểm thấp nhất đến điểm cao nhất là $%s\\text{ cm}$' % (kc_sai)
        lg2 = 'Hiệu giữa giá trị lớn nhất và nhỏ nhất là $%s - %s = %s$ đơn vị. Trên Biểu đồ $2$, mỗi $1\\text{ cm}$ ứng với $5$ đơn vị nên khoảng cách theo chiều thẳng đứng là $\\dfrac{%s}{5} = %s\\text{ cm}$.' % (m5, m1, bien_thien, bien_thien, kc_str)

        da3_d = '\\True Giá trị thực tế được biểu diễn tại $t = 3$ trên Biểu đồ $2$ bằng với trên Biểu đồ $1$'
        da3_s = 'Giá trị thực tế được biểu diễn tại $t = 3$ trên Biểu đồ $2$ lớn hơn trên Biểu đồ $1$'
        lg3 = 'Việc thay đổi gốc và đơn vị chia trục đứng chỉ làm thay đổi độ dốc trực quan của hình vẽ, không làm thay đổi giá trị dữ liệu thực tế ($M = %s$ tại $t = 3$).' % (m3)

        da4_d = '\\True Biểu đồ $2$ tuân thủ đúng lưu ý kĩ thuật khi biểu diễn các số liệu lớn có độ chênh lệch nhỏ'
        da4_s = 'Biểu đồ $1$ tuân thủ đúng lưu ý kĩ thuật hơn Biểu đồ $2$ trong trường hợp này'
        lg4 = 'Theo lưu ý kĩ thuật vẽ biểu đồ đoạn thẳng, khi số liệu lớn trong khi độ chênh lệch giữa các số liệu nhỏ thì không nên vẽ trục đứng bắt đầu từ $0$ (như Biểu đồ $2$).'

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
