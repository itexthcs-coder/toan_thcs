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

def bt_dang2_p2_b3_c5_ds7(self):
    # Dạng 2: Xác định tọa độ các điểm trên đường gấp khúc theo quy luật tăng giảm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        yA = random.randint(8, 15)
        inc1 = random.randint(3, 6)
        yB = yA + inc1
        dec1 = random.randint(4, inc1 + 3)
        yC = yB - dec1
        inc2 = 2 * inc1
        yD = yC + inc2
        tong = yA + yB + yC + yD
        hieu_DA = yD - yA

        noidungcauhoi = (
            'Một biểu đồ đoạn thẳng gồm $4$ điểm liên tiếp $A, B, C, D$ ứng với $4$ mốc thời gian cách đều nhau là $t_1, t_2, t_3, t_4$. Biết tung độ của điểm $A$ là $%s$; đoạn thẳng $AB$ đi lên với mức tăng $%s$ đơn vị; đoạn thẳng $BC$ đi xuống với mức giảm $%s$ đơn vị; đoạn thẳng $CD$ đi lên với mức tăng gấp đôi mức tăng của $AB$.'
            % (yA, inc1, dec1)
        )

        da1_d = '\\True Tung độ của điểm $C$ bằng $%s$' % (yC)
        da1_s = 'Tung độ của điểm $C$ bằng $%s$' % (yC + 2)
        lg1 = 'Tung độ của điểm $B$ là $%s + %s = %s$. Tung độ của điểm $C$ là $%s - %s = %s$.' % (yA, inc1, yB, yB, dec1, yC)

        da2_d = '\\True Tung độ của điểm $D$ lớn hơn tung độ của điểm $A$ là $%s$ đơn vị' % (hieu_DA)
        da2_s = 'Tung độ của điểm $D$ lớn hơn tung độ của điểm $A$ là $%s$ đơn vị' % (hieu_DA + 3)
        lg2 = 'Mức tăng của đoạn $CD$ là $2 \\cdot %s = %s$ đơn vị. Tung độ của điểm $D$ là $%s + %s = %s$. Khi đó tung độ điểm $D$ lớn hơn điểm $A$ là $%s - %s = %s$ đơn vị.' % (inc1, inc2, yC, inc2, yD, yD, yA, hieu_DA)

        da3_d = '\\True Đoạn thẳng $CD$ có độ dốc lớn hơn đoạn thẳng $AB$'
        da3_s = 'Đoạn thẳng $CD$ có độ dốc bằng đoạn thẳng $AB$'
        lg3 = 'Vì các mốc thời gian cách đều nhau, mức tăng trên $CD$ là $%s$ đơn vị lớn hơn mức tăng trên $AB$ là $%s$ đơn vị nên đoạn thẳng $CD$ dốc hơn đoạn thẳng $AB$.' % (inc2, inc1)

        da4_d = '\\True Tổng tung độ của cả $4$ điểm trên biểu đồ bằng $%s$' % (tong)
        da4_s = 'Tổng tung độ của cả $4$ điểm trên biểu đồ bằng $%s$' % (tong - 4)
        lg4 = 'Tổng tung độ của $4$ điểm $A, B, C, D$ là $%s + %s + %s + %s = %s$.' % (yA, yB, yC, yD, tong)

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
