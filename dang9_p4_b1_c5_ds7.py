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

def bt_dang9_p4_b1_c5_ds7(self):
    # Dạng 9: Suy luận ngược từ kết luận thống kê để tìm lỗ hổng mẫu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_nguoi = random.choice([80, 100, 120, 150])
        ti_le = random.choice([98, 100])
        ky_nang = random.choice([
            "biết sử dụng thành thạo phần mềm lập trình Python",
            "biết chơi thành thạo ít nhất hai loại nhạc cụ cổ điển",
            "có khả năng giao tiếp trôi chảy bằng tiếng Nhật"
        ])

        noidungcauhoi = (
            '''Một bài báo đăng tải kết quả của một cuộc khảo sát trên $%s$ người và đi đến kết luận: \\textit{``Có tới $%s\\%%$ người dân hiện nay %s''}.\\\\
a) Dữ liệu thu được khi hỏi từng người về việc có hay không kỹ năng trên thuộc loại dữ liệu nào?\\\\
b) Bằng kiến thức về tính đại diện của dữ liệu, hãy chỉ ra ít nhất $2$ khả năng về nhóm đối tượng đã được chọn để khảo sát khiến kết luận trên bị sai lệch và không thể áp dụng cho toàn bộ dân số.'''
            % (so_nguoi, ti_le, ky_nang)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Khi hỏi từng người câu hỏi ``Có'' hoặc ``Không'', dữ liệu thu được là \\textbf{dữ liệu không là số} (dữ liệu định tính) và không mang tính chất sắp xếp thứ tự cao thấp.
\\item Kết luận trên không hợp lí vì mẫu khảo sát gồm $%s$ người không đảm bảo tính đại diện cho toàn bộ dân số. Hai khả năng thiên lệch về đối tượng được chọn khảo sát có thể là:\\\\
- \\textit{Khả năng 1:} Nhóm khảo sát chỉ phát phiếu tại một câu lạc bộ chuyên ngành, một trường đào tạo chuyên sâu hoặc một diễn đàn trực tuyến dành riêng cho những người đang học tập và làm việc trong lĩnh vực đó.\\\\
- \\textit{Khả năng 2:} Nhóm khảo sát chỉ phỏng vấn một nhóm nghề nghiệp đặc thù hoặc một độ tuổi nhất định có yêu cầu bắt buộc về kỹ năng này, bỏ qua phần lớn người dân thuộc các lứa tuổi và ngành nghề khác trong xã hội.
\\end{enumEX}'''
            % (so_nguoi)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
