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

def bt_dang17_p2_b3_c5_ds7(self):
    # Dạng 17 (Thực tế Năng lượng): Sản lượng điện mặt trời áp mái qua 6 tháng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        e1 = random.choice([300, 320, 340])
        inc12 = random.choice([25, 30])
        e2 = e1 + inc12
        inc23 = random.choice([50, 60])
        e3 = e2 + inc23
        inc34 = inc23 + random.choice([15, 20])
        e4 = e3 + inc34
        inc45 = random.choice([45, 55])
        e5 = e4 + inc45
        dec56 = random.choice([25, 35])
        e6 = e5 - dec56

        q1 = e1 + e2 + e3
        q2 = e4 + e5 + e6

        tabular = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Tháng & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ \\\\ \\hline\n'
            'Sản lượng ($\\text{kWh}$) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (e1, e2, e3, e4, e5, e6)
        )

        noidungcauhoi = (
            'Bảng số liệu dưới đây ghi lại sản lượng điện mặt trời (tính theo $\\text{kWh}$) mà hệ thống áp mái của một hộ gia đình tạo ra trong $6$ tháng đầu năm:\\* %s'
            % (tabular)
        )

        da1_d = '\\True Từ Tháng $1$ đến Tháng $5$, sản lượng điện tăng liên tục và đạt đỉnh vào Tháng $5$'
        da1_s = 'Sản lượng điện tăng liên tục trong suốt $6$ tháng đầu năm'
        lg1 = 'Từ Tháng $1$ đến Tháng $5$, sản lượng điện tăng liên tục từ $%s\\text{ kWh}$ lên mức cao nhất là $%s\\text{ kWh}$ vào Tháng $5$, sau đó giảm xuống còn $%s\\text{ kWh}$ vào Tháng $6$.' % (e1, e5, e6)

        da2_d = '\\True Giai đoạn từ Tháng $3$ đến Tháng $4$ có tốc độ tăng sản lượng điện nhanh nhất'
        da2_s = 'Giai đoạn từ Tháng $4$ đến Tháng $5$ có tốc độ tăng sản lượng điện nhanh nhất'
        lg2 = 'Mức tăng qua từng tháng lần lượt là: Tháng $1 \\to 2$ tăng $%s\\text{ kWh}$; Tháng $2 \\to 3$ tăng $%s\\text{ kWh}$; Tháng $3 \\to 4$ tăng $%s\\text{ kWh}$; Tháng $4 \\to 5$ tăng $%s\\text{ kWh}$. Vậy giai đoạn Tháng $3 \\to 4$ tăng nhanh nhất.' % (inc12, inc23, inc34, inc45)

        da3_d = '\\True Vào Tháng $6$, sản lượng điện giảm $%s\\text{ kWh}$ so với Tháng $5$, nguyên nhân thực tế hợp lí có thể là do thời tiết nhiều mây mưa làm giảm bức xạ mặt trời' % (dec56)
        da3_s = 'Vào Tháng $6$, sản lượng điện tăng thêm $%s\\text{ kWh}$ so với Tháng $5$' % (dec56)
        lg3 = 'Từ Tháng $5$ sang Tháng $6$, sản lượng giảm $%s - %s = %s\\text{ kWh}$, phù hợp với yếu tố thời tiết mùa mưa nhiều mây làm giảm hiệu suất pin mặt trời.' % (e5, e6, dec56)

        da4_d = '\\True Tổng sản lượng điện tạo ra trong Quý I (Tháng $1, 2, 3$) ít hơn tổng sản lượng điện tạo ra trong Quý II (Tháng $4, 5, 6$) là $%s\\text{ kWh}$' % (q2 - q1)
        da4_s = 'Tổng sản lượng điện tạo ra trong Quý I (Tháng $1, 2, 3$) nhiều hơn tổng sản lượng điện tạo ra trong Quý II (Tháng $4, 5, 6$)'
        lg4 = 'Tổng sản lượng Quý I là $%s + %s + %s = %s\\text{ kWh}$. Tổng sản lượng Quý II là $%s + %s + %s = %s\\text{ kWh}$. Vậy Quý I ít hơn Quý II là $%s - %s = %s\\text{ kWh}$.' % (e1, e2, e3, q1, e4, e5, e6, q2, q2, q1, q2 - q1)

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
