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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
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

def bt_dang14_p4_b2_c4_hh7(self):
    # Dạng 14: Xác định chu vi và các yếu tố của tam giác bằng nhau có tham số đại số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        x_val = random.choice([2, 3, 4, 5])
        y_val = random.choice([3, 4, 5, 6])
        de_val = 2 * x_val + 1
        ef_val = 3 * y_val - 2
        df_val = x_val + y_val
        chu_vi = de_val + ef_val + df_val

        tabular_code = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Cạnh thứ nhất} & \\textbf{Cạnh thứ hai} & \\textbf{Cạnh thứ ba} \\\\ \\hline\n'
            '$\\Delta DEF$ & $DE = (2x + 1)\\text{ cm}$ & $EF = (3y - 2)\\text{ cm}$ & $DF = (x + y)\\text{ cm}$ \\\\ \\hline\n'
            '$\\Delta HIK$ & $HI = %s\\text{ cm}$ & $IK = %s\\text{ cm}$ & $HK$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (de_val, ef_val)

        noidungcauhoi = (
            '''Cho hai tam giác bằng nhau $\\Delta DEF = \\Delta HIK$ có độ dài các cạnh (đơn vị: $\\text{cm}$) được cho trong bảng sau:\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Tìm các giá trị của $x$ và $y$.
            \\item Tính độ dài cạnh $DF$ và cạnh $HK$.
            \\item Tính chu vi của mỗi tam giác $DEF$ và $HIK$.
            \\end{enumEX}'''
            % (tabular_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $\\Delta DEF = \\Delta HIK$ nên các cặp cạnh tương ứng bằng nhau:\\*
            $DE = HI$, $EF = IK$, $DF = HK$.\\*
            - Từ $DE = HI$ ta có: $2x + 1 = %s \\Rightarrow 2x = %s \\Rightarrow x = %s$.\\*
            - Từ $EF = IK$ ta có: $3y - 2 = %s \\Rightarrow 3y = %s \\Rightarrow y = %s$.
            \\item Thay $x = %s$ và $y = %s$ vào biểu thức độ dài cạnh $DF$, ta được:\\*
            $DF = x + y = %s + %s = %s\\text{ cm}$.\\*
            Vì $HK = DF$ nên $HK = %s\\text{ cm}$.
            \\item Chu vi của tam giác $DEF$ là:\\*
            $C_{\\Delta DEF} = DE + EF + DF = %s + %s + %s = %s\\text{ cm}$.\\*
            Vì $\\Delta DEF = \\Delta HIK$ nên chu vi của tam giác $HIK$ cũng bằng $%s\\text{ cm}$.
            \\end{enumEX}'''
            % (de_val, de_val - 1, x_val, ef_val, ef_val + 2, y_val, x_val, y_val, x_val, y_val, df_val, df_val, de_val, ef_val, df_val, chu_vi, chu_vi)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
