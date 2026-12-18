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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang9_p3_b2_c10_hh7(self):
    k = random.choice([1, 2])
    b = 4 * k + random.randint(1, 4)
    a = b + 6 * k
    h_day = 4 * k
    c_ben = 5 * k
    h = random.randint(4, 9)
    C = a + b + 2 * c_ben
    L = 2 * C + 4 * h
    s_day = ((a + b) * h_day) // 2
    V = s_day * h

    noidungcauhoi = (
        '''Một hình lăng trụ đứng tứ giác có chiều cao $%s\\text{ cm}$, mặt đáy là hình thang cân có cạnh bên dài $%s\\text{ cm}$, đường cao hình thang dài $%s\\text{ cm}$ và đáy lớn hơn đáy nhỏ là $%s\\text{ cm}$ (không phải tổng). Biết tổng độ dài tất cả $12$ cạnh của hình lăng trụ đứng bằng $%s\\text{ cm}$. Thể tích của hình lăng trụ đứng bằng bao nhiêu $\\text{cm}^3$?'''
        % (str(h), str(c_ben), str(h_day), str(6 * k), str(L))
    )
    # Clean wording without "(không phải tổng)"
    noidungcauhoi = (
        '''Một hình lăng trụ đứng tứ giác có chiều cao $%s\\text{ cm}$ và tổng độ dài tất cả $12$ cạnh bằng $%s\\text{ cm}$. Mặt đáy là hình thang cân có cạnh bên dài $%s\\text{ cm}$ và chiều cao hình thang bằng $%s\\text{ cm}$. Thể tích của hình lăng trụ đứng đó bằng bao nhiêu $\\text{cm}^3$?'''
        % (str(h), str(L), str(c_ben), str(h_day))
    )
    dapan = '\\shortans[0]{$%s$}\n' % str(V)
    loigiai = (
        '''Tổng độ dài $4$ cạnh bên của hình lăng trụ đứng là $4 \\cdot %s = %s\\text{ cm}$.\\\\
Tổng độ dài $8$ cạnh thuộc hai mặt đáy là $%s - %s = %s\\text{ cm}$, nên chu vi một đáy hình thang cân là $C = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\
Tổng độ dài hai đáy của hình thang cân là $%s - 2 \\cdot %s = %s\\text{ cm}$.\\\\
Diện tích một đáy hình thang là $S_{\\text{đáy}} = \\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$.\\\\
Vậy thể tích của hình lăng trụ đứng là $V = %s \\cdot %s = %s\\text{ cm}^3$.'''
        % (str(h), str(4 * h), str(L), str(4 * h), str(2 * C), str(2 * C), str(C), str(C), str(c_ben), str(a + b), str(a + b), str(h_day), str(s_day), str(s_day), str(h), str(V))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
