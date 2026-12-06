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

def bt_dang8_p4_b2_c4_hh7(self):
    # Dạng 8: Tính số đo góc dựa vào tính chất hai tam giác bằng nhau kết hợp tổng ba góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_a = random.choice([40, 45, 50, 55, 60])
        goc_b = random.choice([65, 70, 75, 80])
        goc_c = 180 - goc_a - goc_b
        tong_an = goc_a + goc_b
        hieu_bp = goc_b - goc_c

        tabular_code = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tam giác} & \\textbf{Góc thứ nhất} & \\textbf{Góc thứ hai} & \\textbf{Góc thứ ba} \\\\ \\hline\n'
            '$\\Delta ABC$ & $\\widehat{A}$ & $\\widehat{B}$ & $\\widehat{C}$ \\\\ \\hline\n'
            '$\\Delta MNP$ & $\\widehat{M}$ & $\\widehat{N}$ & $\\widehat{P}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hai tam giác bằng nhau $\\Delta ABC = \\Delta MNP$ có bảng đối chiếu các góc tương ứng như sau:\\*
            %s
            Biết rằng $\\widehat{A} + \\widehat{N} = %s^\\circ$ và $\\widehat{B} - \\widehat{P} = %s^\\circ$.\\*
            \\begin{enumEX}[a)]{1}
            \\item Viết các cặp góc tương ứng bằng nhau của hai tam giác trên.
            \\item Tính số đo các góc $\\widehat{A}, \\widehat{B}, \\widehat{C}$ của tam giác $ABC$.
            \\item Suy ra số đo các góc $\\widehat{M}, \\widehat{N}, \\widehat{P}$ của tam giác $MNP$.
            \\end{enumEX}'''
            % (tabular_code, tong_an, hieu_bp)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $\\Delta ABC = \\Delta MNP$ nên các cặp góc tương ứng bằng nhau là:\\*
            $\\widehat{A} = \\widehat{M}$, $\\widehat{B} = \\widehat{N}$, $\\widehat{C} = \\widehat{P}$.
            \\item Thay $\\widehat{N} = \\widehat{B}$ và $\\widehat{P} = \\widehat{C}$ vào các hệ thức đề bài đã cho, ta được:\\*
            $\\widehat{A} + \\widehat{B} = %s^\\circ$ (1)\\*
            $\\widehat{B} - \\widehat{C} = %s^\\circ \\Rightarrow \\widehat{C} = \\widehat{B} - %s^\\circ$ (2)\\*
            Xét $\\Delta ABC$, theo định lí tổng ba góc trong một tam giác ta có:\\*
            $\\widehat{A} + \\widehat{B} + \\widehat{C} = 180^\\circ$.\\*
            Thay (1) vào biểu thức trên, ta được:\\*
            $%s^\\circ + \\widehat{C} = 180^\\circ \\Rightarrow \\widehat{C} = 180^\\circ - %s^\\circ = %s^\\circ$.\\*
            Thay $\\widehat{C} = %s^\\circ$ vào (2), ta tính được:\\*
            $\\widehat{B} = %s^\\circ + %s^\\circ = %s^\\circ$.\\*
            Từ (1) suy ra: $\\widehat{A} = %s^\\circ - %s^\\circ = %s^\\circ$.
            \\item Từ kết quả câu a và câu b, ta suy ra số đo các góc của tam giác $MNP$ là:\\*
            $\\widehat{M} = \\widehat{A} = %s^\\circ$; $\\widehat{N} = \\widehat{B} = %s^\\circ$; $\\widehat{P} = \\widehat{C} = %s^\\circ$.
            \\end{enumEX}'''
            % (tong_an, hieu_bp, hieu_bp, tong_an, tong_an, goc_c, goc_c, goc_c, hieu_bp, goc_b, tong_an, goc_b, goc_a, goc_a, goc_b, goc_c)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
