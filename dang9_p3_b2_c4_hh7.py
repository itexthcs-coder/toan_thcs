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

def bt_dang9_p3_b2_c4_hh7(self):
    # Dạng 9: Tính độ dài cạnh (số thập phân) từ trường hợp bằng nhau c.c.c và chu vi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            ab = round(randint(35, 65) / 10, 1)
            bc = round(randint(45, 75) / 10, 1)
            ac = round(randint(55, 85) / 10, 1)
            if ab + bc > ac and ab + ac > bc and bc + ac > ab:
                break
        cv = round(ab + bc + ac, 1)

        def fmt(val):
            s = f"{val:.1f}"
            return s[:-2] if s.endswith('.0') else s.replace('.', ',')

        ab_s = fmt(ab)
        bc_s = fmt(bc)
        ac_s = fmt(ac)
        cv_s = fmt(cv)

        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|}\n'
            '\\hline\n'
            'Tam giác & Cạnh 1 & Cạnh 2 & Cạnh 3 & Chu vi \\\\ \\hline\n'
            '$\\Delta ABC$ & $AB = %s\\text{ cm}$ & $BC = %s\\text{ cm}$ & $AC = ?$ & \\\\ \\hline\n'
            '$\\Delta DEF$ & $DE = %s\\text{ cm}$ & $EF = %s\\text{ cm}$ & $DF = AC$ & $%s\\text{ cm}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (ab_s, bc_s, ab_s, bc_s, cv_s)

        noidungcauhoi = (
            'Cho hai tam giác $ABC$ và $DEF$ có số đo các cạnh và chu vi được cho trong bảng sau. '
            'Độ dài cạnh $AC$ bằng bao nhiêu xăng-ti-mét?\n%s'
            % bang_minh_hoa
        )

        dapan = '\\shortans[0]{$%s$}\n' % ac_s

        loigiai = (
            'Xét $\\Delta ABC$ và $\\Delta DEF$ có:\\\\*\n'
            '- $AB = DE = %s\\text{ cm}$;\\\\*\n'
            '- $BC = EF = %s\\text{ cm}$;\\\\*\n'
            '- $AC = DF$ (theo giả thiết).\\\\*\n'
            'Suy ra $\\Delta ABC = \\Delta DEF$ (c.c.c).\\\\*\n'
            'Chu vi của $\\Delta DEF$ bằng $%s\\text{ cm}$ nên ta có:\\\\*\n'
            '$DE + EF + DF = %s \\Rightarrow %s + %s + DF = %s \\Rightarrow DF = %s - %s - %s = %s\\text{ (cm)}$.\\\\*\n'
            'Vậy $AC = DF = %s\\text{ cm}$.'
            % (ab_s, bc_s, cv_s, cv_s, ab_s, bc_s, cv_s, cv_s, ab_s, bc_s, ac_s, ac_s)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
