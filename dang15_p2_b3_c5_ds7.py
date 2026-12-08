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

def bt_dang15_p2_b3_c5_ds7(self):
    # Dạng 15: Tìm các điểm dữ liệu trung gian dựa vào tỉ lệ mức tăng (độ dốc)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d = random.randint(4, 8)
        p1 = random.choice([15, 20, 25])
        p2 = p1 + d
        p3 = p2 + 2 * d
        p4 = p3 + 3 * d
        p5_dubao = p4 + 3 * d

        noidungcauhoi = (
            'Cho biểu đồ đoạn thẳng gồm $4$ điểm $P_1, P_2, P_3, P_4$ ứng với $4$ tháng liên tiếp (Tháng $1$ đến Tháng $4$). Biết giá trị tại Tháng $1$ là $%s$, giá trị tại Tháng $4$ là $%s$. Biết mức tăng từ Tháng $2$ sang Tháng $3$ gấp đôi mức tăng từ Tháng $1$ sang Tháng $2$, và mức tăng từ Tháng $3$ sang Tháng $4$ gấp ba lần mức tăng từ Tháng $1$ sang Tháng $2$.'
            % (p1, p4)
        )

        da1_d = '\\True Mức tăng từ Tháng $1$ sang Tháng $2$ là $%s$ đơn vị' % (d)
        da1_s = 'Mức tăng từ Tháng $1$ sang Tháng $2$ là $%s$ đơn vị' % (d + 2)
        lg1 = 'Gọi mức tăng từ Tháng $1$ sang Tháng $2$ là $d$. Khi đó mức tăng từ Tháng $2$ sang Tháng $3$ là $2d$, từ Tháng $3$ sang Tháng $4$ là $3d$. Ta có $d + 2d + 3d = %s - %s \\Leftrightarrow 6d = %s \\Leftrightarrow d = %s$.' % (p4, p1, p4 - p1, d)

        da2_d = '\\True Giá trị tại Tháng $3$ là $%s$' % (p3)
        da2_s = 'Giá trị tại Tháng $3$ là $%s$' % (p3 - d)
        lg2 = 'Giá trị tại Tháng $2$ là $%s + %s = %s$. Giá trị tại Tháng $3$ là $%s + 2 \\cdot %s = %s$.' % (p1, d, p2, p2, d, p3)

        da3_d = '\\True Trên biểu đồ, đoạn nối Tháng $3$ và Tháng $4$ có mức tăng gấp $3$ lần đoạn nối Tháng $1$ và Tháng $2$'
        da3_s = 'Trên biểu đồ, đoạn nối Tháng $3$ và Tháng $4$ có mức tăng gấp $2$ lần đoạn nối Tháng $1$ và Tháng $2$'
        lg3 = 'Mức tăng từ Tháng $3$ sang Tháng $4$ là $3d = %s$ đơn vị, gấp $3$ lần mức tăng từ Tháng $1$ sang Tháng $2$ ($%s$ đơn vị).' % (3 * d, d)

        da4_d = '\\True Nếu duy trì mức tăng của giai đoạn Tháng $3$ – Tháng $4$ cho Tháng $5$ thì giá trị tại Tháng $5$ đạt $%s$' % (p5_dubao)
        da4_s = 'Nếu duy trì mức tăng của giai đoạn Tháng $3$ – Tháng $4$ cho Tháng $5$ thì giá trị tại Tháng $5$ đạt $%s$' % (p4 + d)
        lg4 = 'Mức tăng giai đoạn Tháng $3$ – Tháng $4$ là $%s$ đơn vị. Nếu duy trì mức tăng này cho Tháng $5$ thì giá trị đạt $%s + %s = %s$.' % (3 * d, p4, 3 * d, p5_dubao)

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
