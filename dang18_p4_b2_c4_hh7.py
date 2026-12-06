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

def bt_dang18_p4_b2_c4_hh7(self):
    # Dạng 18: Ứng dụng thực tế - Thiết kế thủ công cắt cánh diều cân đối
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_val = random.choice([40, 45, 50])
        cb_val = random.choice([60, 65, 70])
        goc_bad = random.choice([90, 100, 110])
        goc_bcd = random.choice([50, 60, 70])
        goc_bac = goc_bad // 2
        goc_bca = goc_bcd // 2
        goc_abc = 180 - goc_bac - goc_bca

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,2.5);\n'
            '\\coordinate (C) at (0,-2.8);\n'
            '\\coordinate (B) at (-2,0.7);\n'
            '\\coordinate (D) at (2,0.7);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Khi làm một chiếc diều hình tứ giác $ABCD$, người nghệ nhân uốn hai nan tre viền sao cho cặp cạnh trên bằng nhau ($AB = AD = %s\\text{ cm}$) và cặp cạnh dưới bằng nhau ($CB = CD = %s\\text{ cm}$), đồng thời buộc thanh xương sống $AC$ làm trục giữa. Biết góc ở đỉnh trên của diều là $\\widehat{BAD} = %s^\\circ$ và góc ở đuôi diều là $\\widehat{BCD} = %s^\\circ$.\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh hai nửa cánh diều $\\Delta ABC$ và $\\Delta ADC$ bằng nhau.
            \\item Tính số đo góc ở hai bên cánh diều $\\widehat{ABC}$ và $\\widehat{ADC}$ để đảm bảo diều cân bằng khi bay.
            \\end{enumEX}'''
            % (ab_val, cb_val, goc_bad, goc_bcd, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABC$ và $\\Delta ADC$ có:\\*
            $AB = AD = %s\\text{ cm}$ (giả thiết);\\*
            $CB = CD = %s\\text{ cm}$ (giả thiết);\\*
            $AC$ là cạnh chung.\\*
            Vậy $\\Delta ABC = \\Delta ADC$ (c.c.c).
            \\item Từ $\\Delta ABC = \\Delta ADC$ (chứng minh ở câu a) suy ra các cặp góc tương ứng bằng nhau:\\*
            $\\widehat{BAC} = \\widehat{DAC}$ và $\\widehat{BCA} = \\widehat{DCA}$.\\*
            Do đó:\\*
            $\\widehat{BAC} = \\dfrac{\\widehat{BAD}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$;\\*
            $\\widehat{BCA} = \\dfrac{\\widehat{BCD}}{2} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\*
            Xét $\\Delta ABC$, theo định lí tổng ba góc trong một tam giác ta có:\\*
            $\\widehat{ABC} = 180^\\circ - \\widehat{BAC} - \\widehat{BCA} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$.\\*
            Vì $\\Delta ABC = \\Delta ADC$ nên góc ở hai bên cánh diều bằng nhau: $\\widehat{ADC} = \\widehat{ABC} = %s^\\circ$.
            \\end{enumEX}'''
            % (ab_val, cb_val, goc_bad, goc_bac, goc_bcd, goc_bca, goc_bac, goc_bca, goc_abc, goc_abc)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
