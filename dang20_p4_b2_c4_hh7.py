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

def bt_dang20_p4_b2_c4_hh7(self):
    # Dạng 20: Ứng dụng thực tế - Kiến trúc lắp ghép các tấm kính tam giác trang trí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([10, 15, 20])
        c1 = 3 * k
        c2 = 4 * k
        c3 = 5 * k
        goc_c = random.choice([35, 36, 37, 38])
        goc_b = 90 - goc_c

        tabular_code = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Tấm kính} & \\textbf{Cạnh ngắn} & \\textbf{Cạnh trung bình} & \\textbf{Cạnh dài} \\\\ \\hline\n'
            '$\\Delta ABC$ & $AB = %s\\text{ cm}$ & $AC = %s\\text{ cm}$ & $BC = %s\\text{ cm}$ \\\\ \\hline\n'
            '$\\Delta DEF$ & $DE = %s\\text{ cm}$ & $DF = %s\\text{ cm}$ & $EF = %s\\text{ cm}$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (c1, c2, c3, c1, c2, c3)

        noidungcauhoi = (
            '''Một ô cửa sổ nghệ thuật được ghép từ hai tấm kính hình tam giác $\\Delta ABC$ và $\\Delta DEF$ lắp khít vào hai khung thép có kích thước các cạnh được cho trong bảng thông số kĩ thuật sau:\\*
            %s
            Biết tấm kính $\\Delta ABC$ là tam giác vuông tại đỉnh $A$ và góc nhọn nhỏ nhất đo được là $\\widehat{ACB} = %s^\\circ$.\\*
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng hai tấm kính $\\Delta ABC$ và $\\Delta DEF$ bằng nhau.
            \\item Tính số đo các góc còn lại của cả hai tấm kính để người thợ cắt kính điều chỉnh máy cắt chính xác.
            \\end{enumEX}'''
            % (tabular_code, goc_c)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABC$ và $\\Delta DEF$ có:\\*
            $AB = DE = %s\\text{ cm}$ (theo bảng thông số);\\*
            $AC = DF = %s\\text{ cm}$ (theo bảng thông số);\\*
            $BC = EF = %s\\text{ cm}$ (theo bảng thông số).\\*
            Vậy $\\Delta ABC = \\Delta DEF$ (c.c.c).
            \\item Xét tam giác $ABC$ vuông tại $A$ ($\\widehat{BAC} = 90^\\circ$), ta có:\\*
            $\\widehat{ABC} + \\widehat{ACB} = 90^\\circ \\Rightarrow \\widehat{ABC} = 90^\\circ - %s^\\circ = %s^\\circ$.\\*
            Vì $\\Delta ABC = \\Delta DEF$ (chứng minh ở câu a) nên các góc tương ứng của hai tấm kính bằng nhau:\\*
            - $\\widehat{EDF} = \\widehat{BAC} = 90^\\circ$;\\*
            - $\\widehat{DEF} = \\widehat{ABC} = %s^\\circ$;\\*
            - $\\widehat{DFE} = \\widehat{ACB} = %s^\\circ$.
            \\end{enumEX}'''
            % (c1, c2, c3, goc_c, goc_b, goc_b, goc_c)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
