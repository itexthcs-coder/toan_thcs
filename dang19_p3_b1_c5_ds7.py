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
def bt_dang19_p3_b1_c5_ds7(self):
    # Dạng 19: Ứng dụng giao thông đô thị - Lọc dữ liệu định tính và tính trung bình số liệu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v1 = randint(52, 65)
        v2 = randint(50, 64)
        v3 = 3 * randint(54, 62) - v1 - v2
        v_tb = (v1 + v2 + v3) // 3
        vt1 = randint(40, 49)
        vt2 = randint(42, 50)
        vk1 = randint(48, 56)
        kq_str = str(v_tb)

        bang_tex = (
            '\\begin{center}\\begin{tabular}{|c|c|c|c|}\\hline '
            'STT & Biển số xe & Tốc độ ($\\text{km/h}$) & Loại xe \\\\ \\hline '
            'Xe $1$ & \\texttt{30A-567.89} & $%s$ & Con \\\\ \\hline '
            'Xe $2$ & \\texttt{29C-123.45} & $%s$ & Tải \\\\ \\hline '
            'Xe $3$ & \\texttt{14B-888.99} & $%s$ & Khách \\\\ \\hline '
            'Xe $4$ & \\texttt{30E-432.10} & $%s$ & Con \\\\ \\hline '
            'Xe $5$ & \\texttt{99A-111.22} & $%s$ & Con \\\\ \\hline '
            'Xe $6$ & \\texttt{15H-777.66} & $%s$ & Tải \\\\ \\hline '
            '\\end{tabular}\\end{center}'
            % (v1, vt1, vk1, v2, v3, vt2)
        )

        noidungcauhoi = (
            '''Tại một trạm thu phí tự động, hệ thống ghi lại thông tin của $6$ phương tiện đi qua trong $1$ phút như bảng sau: %s Dựa trên các dữ liệu định lượng (số liệu) thu thập được ở trên, hãy tính tốc độ trung bình (đơn vị: $\\text{km/h}$) của nhóm xe Con đi qua trạm.'''
            % (bang_tex)
        )

        loigiai = (
            '''Lọc theo dữ liệu định tính \\textit{Loại xe}, nhóm xe Con gồm $3$ phương tiện: Xe $1$, Xe $4$ và Xe $5$ với tốc độ lần lượt là $%s\\text{ km/h}$; $%s\\text{ km/h}$ và $%s\\text{ km/h}$.\\\\
Tốc độ trung bình của nhóm xe Con đi qua trạm là:\\\\
$\\dfrac{%s + %s + %s}{3} = \\dfrac{%s}{3} = %s\\text{ (km/h)}$.'''
            % (v1, v2, v3, v1, v2, v3, v1 + v2 + v3, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
